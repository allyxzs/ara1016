import json
import re
import subprocess
import sys
import threading
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from urban_climate_guide import core  # noqa: E402
from urban_climate_guide.server import make_server  # noqa: E402
from urban_climate_guide.web import PAGE  # noqa: E402

BASE = {"surface": "asphalt", "shade_pct": 12, "green_roof_m2": 0,
        "drainage": "poor", "heat_sensitivity": "high", "budget_level": "medium"}


class CoreTests(unittest.TestCase):
    def test_demo_deterministic_and_ranked(self):
        a, b = core.demo(), core.demo()
        self.assertEqual(a, b)
        self.assertTrue(a["demo"])
        recs = a["recommendations"]
        self.assertEqual([r["rank"] for r in recs], [1, 2, 3, 4])
        priorities = [r["priority"] for r in recs]
        self.assertEqual(priorities, sorted(priorities, reverse=True))
        self.assertEqual({r["id"] for r in recs},
                         {"shade", "green_roof", "drainage", "thermal_comfort"})
        for r in recs:
            self.assertTrue(r["title"] and r["justification"])
            self.assertIn(r["cost_level"], (1, 2, 3))
            self.assertIn(r["effort_level"], (1, 2, 3))

    def test_scores_bounds_and_direction(self):
        hot = core.scores(BASE)
        cool = core.scores({"surface": "grass", "shade_pct": 55, "green_roof_m2": 80,
                            "drainage": "good", "heat_sensitivity": "low",
                            "budget_level": "high"})
        for value in list(hot.values()) + list(cool.values()):
            self.assertGreaterEqual(value, 0)
            self.assertLessEqual(value, 100)
        self.assertGreater(cool["overall"], hot["overall"])
        self.assertEqual(cool["shade"], 100)
        more_shade = core.scores({**BASE, "shade_pct": 32})
        self.assertGreater(more_shade["shade"], hot["shade"])
        self.assertGreater(more_shade["thermal_comfort"], hot["thermal_comfort"])

    def test_budget_changes_priority_of_expensive_works(self):
        low = {r["id"]: r for r in core.guide({**BASE, "budget_level": "low"})["recommendations"]}
        high = {r["id"]: r for r in core.guide({**BASE, "budget_level": "high"})["recommendations"]}
        self.assertLess(low["green_roof"]["priority"], high["green_roof"]["priority"])
        self.assertEqual(low["shade"]["priority"], high["shade"]["priority"])

    def test_maintain_when_already_good(self):
        result = core.guide({"surface": "grass", "shade_pct": 60, "green_roof_m2": 90,
                             "drainage": "good", "heat_sensitivity": "low",
                             "budget_level": "low"})
        self.assertTrue(all(r["kind"] == "maintain" for r in result["recommendations"]))

    def test_validation(self):
        for bad in ({**BASE, "surface": "lava"}, {**BASE, "shade_pct": 140},
                    {**BASE, "drainage": "meh"}, {**BASE, "budget_level": "rich"},
                    {**BASE, "green_roof_m2": -1}, "nope"):
            with self.assertRaises(ValueError):
                core.guide(bad)
        with self.assertRaises(ValueError):
            core.guide(BASE, lang="fr")

    def test_trilingual_core(self):
        titles = {}
        for lang in ("en", "pt", "es"):
            result = core.guide(BASE, lang=lang)
            self.assertEqual(result["lang"], lang)
            titles[lang] = result["recommendations"][0]["title"]
            self.assertTrue(result["verdict"] and result["note"])
        self.assertEqual(len(set(titles.values())), 3)
        self.assertEqual(set(core.TEXTS["en"]), set(core.TEXTS["pt"]))
        self.assertEqual(set(core.TEXTS["en"]), set(core.TEXTS["es"]))

    def test_grafico_deterministic(self):
        svg = core.grafico_svg()
        self.assertEqual(svg, core.grafico_svg())
        self.assertIn("<svg", svg)
        self.assertIn("#a3e635", svg)
        self.assertEqual((ROOT / "assets" / "grafico.svg").read_text(encoding="utf-8"), svg)


class PageAndApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = make_server(port=0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def _get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=5) as r:
            return r.status, r.read().decode("utf-8")

    def test_health_demo_and_guide(self):
        status, body = self._get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1016", "porta": 10160})
        _, body = self._get("/api/demo?lang=pt")
        self.assertEqual(json.loads(body)["lang"], "pt")
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/guide",
            data=json.dumps({"profile": BASE, "lang": "es"}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=5) as r:
            data = json.loads(r.read())
        self.assertEqual(data["lang"], "es")
        self.assertEqual(len(data["recommendations"]), 4)
        # flat profile body also works
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/guide",
            data=json.dumps(BASE).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=5) as r:
            self.assertEqual(json.loads(r.read())["lang"], "en")

    def test_page_trilingual_structure(self):
        status, html = self._get("/")
        self.assertEqual(status, 200)
        self.assertEqual(html, PAGE)
        for marker in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "localStorage", "ara1016-lang", 'document.documentElement.lang',
                       "/api/guide", "flex-wrap", "minmax"):
            self.assertIn(marker, html)
        self.assertIn('<html lang="en">', html)  # English default
        sections = dict(re.findall(r"\n  (en|pt|es): \{(.*?)\n  \}", html, re.S))
        self.assertEqual(set(sections), {"en", "pt", "es"})
        key_sets = {lang: set(re.findall(r'(\w+):\s*"', body))
                    for lang, body in sections.items()}
        self.assertEqual(key_sets["en"], key_sets["pt"])
        self.assertEqual(key_sets["en"], key_sets["es"])
        self.assertGreaterEqual(len(key_sets["en"]), 35)


class RepoTests(unittest.TestCase):
    def test_readmes_trilingual_and_linked(self):
        en = (ROOT / "README.md").read_text(encoding="utf-8")
        pt = (ROOT / "README.pt-BR.md").read_text(encoding="utf-8")
        es = (ROOT / "README.es.md").read_text(encoding="utf-8")
        for text in (en, pt, es):
            self.assertIn("README.md", text)
            self.assertIn("README.pt-BR.md", text)
            self.assertIn("README.es.md", text)
            self.assertIn("assets/demo.gif", text)
            self.assertIn("assets/logo.svg", text)
            self.assertIn("assets/print.png", text)
            self.assertIn("assets/grafico.svg", text)
            self.assertIn("10160", text)
        self.assertIn("Urban Climate Guide", en)
        self.assertIn("Guia de Clima Urbano", pt)
        self.assertIn("Guía de Clima Urbano", es)

    def test_cli_demo_guide_version(self):
        out = subprocess.run([sys.executable, str(ROOT / "bin" / "ara1016"), "--version"],
                             capture_output=True, text=True, timeout=30)
        self.assertEqual(out.stdout.strip(), f"ara1016 {core.VERSAO}")
        out = subprocess.run([sys.executable, str(ROOT / "bin" / "ara1016"), "demo",
                              "--lang", "pt"], capture_output=True, text=True, timeout=30)
        self.assertEqual(json.loads(out.stdout)["lang"], "pt")
        out = subprocess.run([sys.executable, str(ROOT / "bin" / "ara1016"), "guide",
                              str(ROOT / "exemplo" / "perfil.json")],
                             capture_output=True, text=True, timeout=30)
        data = json.loads(out.stdout)
        self.assertEqual(data["profile"]["surface"], "concrete")
        self.assertEqual(len(data["recommendations"]), 4)


if __name__ == "__main__":
    unittest.main()
