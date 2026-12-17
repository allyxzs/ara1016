#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, dark lime plaza UI)."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
BG = (10, 20, 14)
CARD = (18, 34, 22)
LIME = (163, 230, 53)
PALE = (217, 249, 157)
TEXT = (233, 247, 223)
MUTED = (169, 201, 143)
TRACK = (29, 47, 34)


def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"]
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        for name in names:
            try:
                return ImageFont.truetype(base + name, size)
            except OSError:
                pass
    return ImageFont.load_default()


def scene(progress=1.0, active=4):
    """One frame: tree canopy, decision trail, score cards, ranked rows."""
    img = Image.new("RGB", (1280, 800), BG)
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(-40, 1320, 210):  # canopy crowns along the top
        d.ellipse([x, -95, x + 190, 95], fill=(28, 52, 30), outline=(63, 98, 18), width=3)
        d.ellipse([x + 38, -70, x + 140, 40], fill=(38, 68, 34))
    d.rounded_rectangle([70, 92, 392, 128], 18, fill=LIME)
    d.text((92, 100), "ARA 1016 · 127.0.0.1:10160", font=font(17, True), fill=(11, 21, 16))
    d.text((70, 146), "Urban Climate Guide", font=font(52, True), fill=TEXT)
    d.text((70, 212), "Shade · green roof · drainage · thermal comfort — ranked.",
           font=font(24), fill=MUTED)
    for i, code in enumerate(("EN", "PT", "ES")):  # language pills
        x = 1020 + i * 72
        fill = LIME if i == 0 else CARD
        d.rounded_rectangle([x, 96, x + 60, 132], 18, fill=fill, outline=LIME, width=2)
        d.text((x + 16, 104), code, font=font(18, True),
               fill=(11, 21, 16) if i == 0 else PALE)

    # decision trail card
    d.rounded_rectangle([70, 262, 1210, 452], 26, fill=CARD, outline=(60, 95, 45), width=2)
    d.text((100, 284), "The decision trail", font=font(26, True), fill=TEXT)
    nodes = [("1", "Shade", "30.0"), ("2", "Green roof", "0.0"),
             ("3", "Drainage", "16.0"), ("4", "Thermal comfort", "15.1")]
    centers = [215 + i * 285 for i in range(4)]
    for x0, x1 in zip(centers, centers[1:]):  # dashed path
        for x in range(x0 + 34, x1 - 30, 26):
            d.line([x, 356, x + 15, 356], fill=LIME, width=4)
    for i, ((num, label, score), cx) in enumerate(zip(nodes, centers)):
        lit = i < active
        d.ellipse([cx - 34, 322, cx + 34, 390], fill=LIME if lit else TRACK,
                  outline=LIME, width=3)
        d.text((cx - 8, 338), num, font=font(30, True),
               fill=(11, 21, 16) if lit else MUTED)
        w = d.textlength(label, font=font(22, True))
        d.text((cx - w / 2, 402), label, font=font(22, True), fill=TEXT if lit else MUTED)

    # score cards
    scores = [("Overall", 16.7), ("Shade", 30.0), ("Green roof", 0.0),
              ("Drainage", 16.0), ("Thermal", 15.1)]
    for i, (label, value) in enumerate(scores):
        x = 70 + i * 232
        d.rounded_rectangle([x, 482, x + 212, 606], 22, fill=CARD, outline=(60, 95, 45), width=2)
        d.text((x + 22, 500), f"{value * progress:.1f}", font=font(44, True), fill=PALE)
        d.text((x + 22, 556), label, font=font(19), fill=MUTED)
        d.rounded_rectangle([x + 22, 584, x + 190, 596], 6, fill=TRACK)
        if value > 0:
            d.rounded_rectangle([x + 22, 584, x + 22 + 168 * value / 100 * progress, 596],
                                6, fill=LIME)

    # ranked recommendation rows
    rows = [("1", "Cool the surface: lighter paving and shaded seats", "impact 100 · cost 2/3"),
            ("2", "Plant and protect shade trees along the walking trail", "impact 91 · cost 1/3"),
            ("3", "Open permeable strips and rain gardens at low points", "impact 84 · cost 2/3")]
    for i, (num, title, meta) in enumerate(rows):
        y = 636 + i * 52
        if progress < (i + 1) / 4:
            continue
        d.ellipse([70, y, 112, y + 42], fill=LIME)
        d.text((85, y + 7), num, font=font(24, True), fill=(11, 21, 16))
        d.text((132, y + 2), title, font=font(22, True), fill=TEXT)
        d.text((132, y + 28), meta, font=font(17), fill=MUTED)
    return img


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    scene().save(ASSETS / "print.png")
    frames = [scene(progress=p, active=a)
              for p, a in [(0.15, 1), (0.4, 2), (0.65, 3), (0.85, 4), (1.0, 4), (1.0, 4)]]
    frames[0].save(ASSETS / "demo.gif", save_all=True, append_images=frames[1:],
                   duration=650, loop=0)
    print("assets/print.png and assets/demo.gif written")


if __name__ == "__main__":
    main()
