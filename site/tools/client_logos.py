"""Cut client logos out of the brand slides in the Axelsio Socmed Posting artifact.

Usage (needs Pillow):  python client_logos.py <artifact assets dir>
Writes  site/src/static/assets/clients/<slug>.png  (transparent, trimmed, native resolution)
and     site/content/clients.json  (width/height per logo, read by build.py).

Each logo sits on a flat background on its slide. The background colour is sampled from the
crop's border, turned into transparency, and anti-aliased edges are un-blended from it, so the
logo keeps its own colours and proportions. Nothing is redrawn. Replace any file here with the
client's master SVG/PNG when it arrives; build.py picks it up by slug.
"""
import json, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/static/assets/clients"

# slug -> (source slide, crop box in source pixels, noise threshold)
SOURCES = {
    "wira-sakti":       ("ws2-29.jpg",     (440, 620, 1400, 805), 22),   # Logo system · primary lockup
    "ancora-prima":     ("apg-02.jpg",     None, 22),                     # Logo system · primary logo
    "sankyu-tech":      ("sk24-cover.jpg", None, 34),                     # ST Advance Solutions mark, 2024 cover
    "renu-tenaga":      ("rt-01.jpg",      None, 30),                     # Brand Guidelines cover lockup
    "binaco":           ("bn-07.jpg",      None, 22),                     # Colour variations · full colour on white
}
# Fractional crops for slides where that is easier to state
FRACTIONS = {
    "ancora-prima": (0.085, 0.32, 0.56, 0.42),
    "sankyu-tech":  (0.80, 0.86, 0.98, 0.96),
    "renu-tenaga":  (0.05, 0.11, 0.27, 0.19),
    "binaco":       (0.07, 0.24, 0.33, 0.43),
}


def border_colour(im):
    w, h = im.size
    px = [im.getpixel((x, y)) for x in range(w) for y in (0, 1, h - 2, h - 1)]
    px += [im.getpixel((x, y)) for y in range(h) for x in (0, 1, w - 2, w - 1)]
    return tuple(sorted(c[i] for c in px)[len(px) // 2] for i in range(3))


def cut(im, t0):
    bg = border_colour(im)
    t1 = t0 + 90
    out = Image.new("RGBA", im.size)
    src, dst = im.load(), out.load()
    for y in range(im.height):
        for x in range(im.width):
            p = src[x, y]
            d = sum((p[i] - bg[i]) ** 2 for i in range(3)) ** 0.5
            a = 0.0 if d <= t0 else 1.0 if d >= t1 else (d - t0) / (t1 - t0)
            if a <= 0:
                dst[x, y] = (0, 0, 0, 0)
                continue
            c = tuple(max(0, min(255, round(bg[i] + (p[i] - bg[i]) / a))) for i in range(3))
            dst[x, y] = c + (round(a * 255),)
    box = out.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
    pad = 2
    return out.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(out.width, box[2] + pad), min(out.height, box[3] + pad)))


def main(assets: Path):
    OUT.mkdir(parents=True, exist_ok=True)
    meta = {}
    for slug, (name, box, t0) in SOURCES.items():
        im = Image.open(assets / name).convert("RGB")
        if box is None:
            f = FRACTIONS[slug]
            box = (int(f[0] * im.width), int(f[1] * im.height), int(f[2] * im.width), int(f[3] * im.height))
        logo = cut(im.crop(box), t0)
        logo.save(OUT / f"{slug}.png", optimize=True)
        meta[slug] = {"width": logo.width, "height": logo.height, "source": name}
        print(slug, logo.size)
    f = ROOT / "content/clients.json"
    keep = {k: v for k, v in json.loads(f.read_text()).items() if k not in SOURCES} if f.exists() else {}
    f.write_text(json.dumps({**meta, **keep}, indent=2) + "\n")  # keeps logos added by other tools (surau_images.py)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
