"""Cut single, focused components out of the Wira Sakti, Ancora Prima and Kleptocrap artifacts.

Usage (needs Pillow):
    python curated_images.py <wira project dir> <ancora project dir> <kleptocrap project dir>

Each <dir> is the artifact's `project/` folder as downloaded:
    Wira Sakti    https://claude.ai/artifact/UXme8PfnSdDBxSG3qr9fmN
    Ancora Prima  https://claude.ai/artifact/2vtUFy63utbDJgCdSn24ES
    Kleptocrap    https://claude.ai/artifact/TSmrJ7Q2qG7SYN3TPsBmje

Pixels are only cropped and resized, never redrawn, recoloured or filtered. A crop removes the page
furniture around a component (page titles, folios, people photos) so the component stands alone.
No image is enlarged: the largest file is the source's own width, capped at 1600 px.
Writes site/src/static/assets/work/<slug>/<name>-{800,1600}.jpg and merges sizes into content/images.json.
"""
import json, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/static/assets/work"
WIDTHS = (800, 1600)

# (slug, name, source index, relative path, crop box in source pixels or None)
ITEMS = [
    # Embroidered badge and name tape: the photo behind the "Sulaman" slot of the profile's In the Field page
    ("wira-sakti", "patch", 0, "w-wira-sakti-tactical-patches-mvj1jxbt-rtt4.png", None),
    # Product-range header and specification table from page 06 (Military Uniform), page 2x export.
    # The hero photo above and the model photos below are left out.
    ("ancora-prima", "spec-table", 1, "export/png/06-military-uniform.png", (0, 551, 1588, 1429)),
    # Colour ratio, faction marks and typefaces from the identity-system export, without its headline and folio
    ("kleptocrap", "red-ink-palette", 2, "export/05-system.png", (0, 520, 1080, 1340)),
]


def main(dirs):
    dirs = [Path(d) for d in dirs]
    manifest = {}
    for slug, name, src, rel, box in ITEMS:
        im = Image.open(dirs[src] / rel).convert("RGB")
        if box:
            im = im.crop(box)
        (OUT / slug).mkdir(parents=True, exist_ok=True)
        for w in WIDTHS:
            o = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            o.save(OUT / slug / f"{name}-{w}.jpg", "JPEG", quality=88, optimize=True, progressive=True)
        big = min(im.width, WIDTHS[-1])
        manifest[f"{slug}/{name}"] = {"width": big, "height": round(im.height * big / im.width),
                                      "small": im.width > WIDTHS[0]}
        print(f"{slug}/{name}", im.size)
    f = ROOT / "content/images.json"
    data = json.loads(f.read_text())
    data.update(manifest)
    f.write_text(json.dumps(data, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:4])
