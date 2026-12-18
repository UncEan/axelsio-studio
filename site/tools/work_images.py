"""Resize project images from the Axelsio Socmed Posting artifact into the site.

Usage (needs Pillow):  python work_images.py <artifact assets dir>
Writes  site/src/static/assets/work/<slug>/<name>-{800,1600}.jpg
and     site/content/images.json  (width/height per image, read by build.py).

Phone screens are composed side by side on Ink, unaltered, so a set of screens
reads as one figure. No other edits are made to the work.
"""
import json, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/static/assets/work"
INK = (12, 13, 14)
WIDTHS = (800, 1600)

# slug -> list of (name, source file | [phone screens to compose])
SETS = {
    "ancora-prima": [("cover", "ap-01.jpg"), ("workwear", "ap-05.jpg"), ("expertise", "ap-03.jpg"),
                     ("tactical", "ap-08.jpg"), ("mark", "apg-01.jpg"), ("construction", "apg-03.jpg"),
                     ("colourways", "apg-04.jpg"), ("military", "ap-06.jpg"), ("overview", "ap-02.jpg")],
    "wira-sakti": [("cover", "ws2-01.jpg"), ("mark", "ws2-28.jpg"), ("logo-system", "ws2-29.jpg"),
                   ("colour-type", "ws2-30.jpg"), ("in-the-field", "ws2-32.jpg"), ("at-a-glance", "ws2-04.jpg"),
                   ("how-we-operate", "ws2-12.jpg"), ("before", "ws-01.jpg")],
    "binaco": [("cover", "bn-01.jpg"), ("voice", "bn-04.jpg"), ("clear-space", "bn-05.jpg"),
               ("colourways", "bn-07.jpg"), ("colour", "bn-09.jpg"), ("photography", "bn-12.jpg")],
    "renu-tenaga": [("cover", "rt-01.jpg"), ("mark", "rt-05.jpg"), ("colour", "rt-12.jpg"),
                    ("type", "rt-15.jpg"), ("stationery", "rt-19.jpg"), ("overview", "rt-02.jpg")],
    "celoreng-digital": [("cover", "wbe-01.jpg"), ("pattern", "wbe-05.jpg"), ("drawing", "wbe-17.jpg"),
                         ("spec-table", "wbe-06.jpg"), ("requirements", "wbe-02.jpg")],
    "sankyu-tech": [("booth", "sk-booth.jpg"), ("cover", "sk-cover.jpg"), ("calendar", "sk-calendar-mock.jpg"),
                    ("notebook", "sk-notebook.jpg"), ("bag", "sk-bag.jpg"), ("cover-2024", "sk24-cover.jpg"),
                    ("bag-2024", "sk24-bag.jpg")],
    "cinema-booking": [("screens", ["cb-mock-1.png", "cb-mock-3.png", "cb-mock-5.png", "cb-mock-8.png"]),
                       ("seats", "cb-mock-3.png")],
    "kleptocrap": [("screens", ["kc-welcome.png", "kc-table.png", "kc-rogue.png"]), ("result", "kc-won.png")],
}


def compose(src_dir, files, w=1600, h=1000):
    canvas = Image.new("RGB", (w, h), INK)
    n = len(files)
    pad = 64
    slot = (w - pad * (n + 1)) / n
    for i, f in enumerate(files):
        im = Image.open(src_dir / f).convert("RGB")
        scale = min(slot / im.width, (h - 2 * pad) / im.height)
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        x = round(pad + i * (slot + pad) + (slot - im.width) / 2)
        canvas.paste(im, (x, (h - im.height) // 2))
    return canvas


def main(src):
    src_dir = Path(src)
    manifest = {}
    for slug, items in SETS.items():
        (OUT / slug).mkdir(parents=True, exist_ok=True)
        for name, source in items:
            im = compose(src_dir, source) if isinstance(source, list) else Image.open(src_dir / source).convert("RGB")
            for w in WIDTHS:
                out = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                out.save(OUT / slug / f"{name}-{w}.jpg", "JPEG", quality=80, optimize=True, progressive=True)
            big = min(im.width, WIDTHS[-1])
            manifest[f"{slug}/{name}"] = {"width": big, "height": round(im.height * big / im.width),
                                          "small": im.width > WIDTHS[0]}
    f = ROOT / "content/images.json"  # merge: keeps sets written by surau_images.py and artifact_images.py
    data = json.loads(f.read_text()) if f.exists() else {}
    f.write_text(json.dumps({**data, **manifest}, indent=1) + "\n")
    print(len(manifest), "images")


if __name__ == "__main__":
    main(sys.argv[1])
