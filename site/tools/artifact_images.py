"""Resize images from the Kleptocrap, Ancora Prima (old version) and The Combover artifacts into the site.

Usage (needs Pillow):
    python artifact_images.py <kleptocrap project dir> <ancora old project dir> <combover project dir>

Each <dir> is the artifact's `project/` folder as downloaded. Writes
site/src/static/assets/work/<slug>/<name>-{800,1600}.jpg and merges sizes into site/content/images.json,
leaving every other entry alone. Images are only resized. Transparent logo files are placed on a plain
background with even padding; nothing is redrawn.
"""
import json, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/static/assets/work"
WIDTHS = (800, 1600)
WHITE = (255, 255, 255)

# slug -> [(name, source index, relative path, flat background for transparent logos or None)]
SETS = {
    "kleptocrap": [
        ("red-ink-hero", 0, "export/campaign/01-hero.png", None),
        ("red-ink-hall", 0, "export/campaign/09-gameplay-ui.png", None),
        ("red-ink-logo", 0, "export/04-logo.png", None),
        ("red-ink-system", 0, "export/05-system.png", None),
        ("red-ink-idea", 0, "export/03-idea.png", None),
    ],
    "ancora-prima": [
        ("old-cover", 1, "scraps/page1.png", None),
        ("old-logo", 1, "scraps/page2.png", None),
        ("old-colour", 1, "scraps/page3.png", None),
        ("old-in-use", 1, "scraps/page5.png", None),
    ],
    "combover": [
        ("storefront", 2, "assets/v2/storefront.png", None),
        ("sign", 2, "assets/v2/sign.png", None),
        ("products", 2, "assets/v2/products.png", None),
        ("card", 2, "assets/v2/card.png", None),
        ("cape", 2, "assets/v2/cape.png", None),
        ("web", 2, "assets/v2/web.png", None),
        ("wordmark", 2, "assets/v2/stacked.png", WHITE),
        ("badge", 2, "assets/v2/badge.png", WHITE),
    ],
}


def flatten(im, bg):
    """Place a transparent logo on a flat ground with padding of 18% of its longer side."""
    im = im.convert("RGBA")
    pad = round(max(im.size) * 0.18)
    c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), bg + (255,))
    c.alpha_composite(im, (pad, pad))
    return c.convert("RGB")


def main(dirs):
    dirs = [Path(d) for d in dirs]
    manifest = {}
    for slug, items in SETS.items():
        (OUT / slug).mkdir(parents=True, exist_ok=True)
        for name, src, rel, bg in items:
            im = Image.open(dirs[src] / rel)
            im = flatten(im, bg) if bg else im.convert("RGB")
            for w in WIDTHS:
                o = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                o.save(OUT / slug / f"{name}-{w}.jpg", "JPEG", quality=82, optimize=True, progressive=True)
            big = min(im.width, WIDTHS[-1])
            manifest[f"{slug}/{name}"] = {"width": big, "height": round(im.height * big / im.width),
                                          "small": im.width > WIDTHS[0]}
    f = ROOT / "content/images.json"
    data = json.loads(f.read_text())
    data.update(manifest)
    f.write_text(json.dumps(data, indent=1) + "\n")
    print(len(manifest), "images")


if __name__ == "__main__":
    main(sys.argv[1:4])
