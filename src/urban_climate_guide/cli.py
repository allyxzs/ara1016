"""CLI for ARA 1016 — Urban Climate Guide (EN default, --lang en|pt|es)."""
import argparse
import json
import sys
from pathlib import Path

from . import core
from .server import serve

HELP = """ARA 1016 Urban Climate Guide — practical decisions for a cooler, drier plaza.

Usage: ara1016 <command> [options]

Commands:
  demo [--lang en|pt|es]        deterministic offline demo (fixed fictional plaza)
  guide PROFILE.json [--lang L] score a site profile and rank interventions
  grafico [FILE] [--lang L]     write the score chart SVG (default assets/grafico.svg)
  serve [--port N]              web UI on 127.0.0.1:10160
  --version / --help

Profile JSON: {"surface": "asphalt|concrete|mixed|soil|grass",
  "shade_pct": 0-100, "green_roof_m2": number,
  "drainage": "poor|ok|good",
  "heat_sensitivity": "low|medium|high", "budget_level": "low|medium|high"}

Local and private: nothing leaves this machine.
"""


def _lang_arg(p):
    p.add_argument("--lang", choices=core.LANGS, default="en")
    return p


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("help", "-h", "--help"):
        print(HELP)
        return 0
    if argv[0] in ("--version", "version"):
        print(f"ara1016 {core.VERSAO}")
        return 0
    command, rest = argv[0], argv[1:]
    try:
        if command == "demo":
            a = _lang_arg(argparse.ArgumentParser(prog="ara1016 demo")).parse_args(rest)
            print(json.dumps(core.demo(a.lang), ensure_ascii=False, indent=2))
        elif command == "guide":
            p = _lang_arg(argparse.ArgumentParser(prog="ara1016 guide"))
            p.add_argument("profile")
            a = p.parse_args(rest)
            profile = json.loads(Path(a.profile).read_text(encoding="utf-8"))
            print(json.dumps(core.guide(profile, lang=a.lang),
                             ensure_ascii=False, indent=2))
        elif command == "grafico":
            p = _lang_arg(argparse.ArgumentParser(prog="ara1016 grafico"))
            p.add_argument("file", nargs="?", default="assets/grafico.svg")
            a = p.parse_args(rest)
            out = Path(a.file)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(core.grafico_svg(a.lang), encoding="utf-8", newline="")
            print(f"chart written to {out}")
        elif command == "serve":
            p = argparse.ArgumentParser(prog="ara1016 serve")
            p.add_argument("--port", type=int, default=core.PORTA)
            a = p.parse_args(rest)
            return serve(a.port)
        else:
            print(f"unknown command: {command}\n\n{HELP}", file=sys.stderr)
            return 2
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
