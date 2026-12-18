"""Build the Surau Ilham Residence 3 project images from the client's Logo Pack.

Usage (needs Pillow):  python surau_images.py <render dir>

<render dir> holds PNG renders of the Logo Pack SVGs (macOS: `qlmanage -t -s 2400 -o <dir> file.svg`),
named <svg file name>.png, plus pattern-navy.svg.png / pattern-paper.svg.png (the brand pattern
tile copied from the letterhead template) and SIR3_Logo_ProfileIcon_Navy_1024px.png.

The logo artwork is never redrawn: each version's alpha comes from its one-colour black render and
its colour from the matching full-colour render. Logos are placed on the backgrounds the client's
Logo Pack guide pairs them with. Writes site/src/static/assets/work/surau-ilham/<name>-{800,1600}.jpg
and merges the sizes into site/content/images.json.
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "src/static/assets/work/surau-ilham"
WIDTHS = (800, 1600)
NAVY, SAND, WHITE, PAPER, INK = (31, 47, 79), (246, 232, 223), (255, 255, 255), (245, 242, 234), (20, 20, 20)


def load(d, name):
    return Image.open(d / f"SIR3_Logo_{name}.svg.png").convert("RGB")


def logo(d, base, colour=None):
    """RGBA logo: alpha from the black render; colour from full-colour render or a flat colour."""
    black = load(d, base.replace("FullColour_LightBG", "OneColour_Black"))
    alpha = ImageChops.invert(black.convert("L"))
    if colour is None:
        full = load(d, base)
        px, ap = full.load(), alpha.load()
        rgb = Image.new("RGB", full.size)
        out = rgb.load()
        for y in range(full.height):
            for x in range(full.width):
                a = ap[x, y] / 255
                out[x, y] = (0, 0, 0) if a < 0.02 else tuple(
                    max(0, min(255, round((px[x, y][i] - (1 - a) * 255) / a))) for i in range(3))
    else:
        rgb = Image.new("RGB", black.size, colour)
    im = rgb.convert("RGBA")
    im.putalpha(alpha)
    return im.crop(alpha.point(lambda v: 255 if v > 8 else 0).getbbox())


def place(canvas, im, cx, cy, h=None, w=None):
    s = (h / im.height) if h else (w / im.width)
    if h and w:
        s = min(h / im.height, w / im.width)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    canvas.alpha_composite(im, (round(cx - im.width / 2), round(cy - im.height / 2)))


def save(name, im, manifest):
    im = im.convert("RGB")
    for w in WIDTHS:
        o = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        o.save(OUT / f"{name}-{w}.jpg", "JPEG", quality=84, optimize=True, progressive=True)
    big = min(im.width, WIDTHS[-1])
    manifest[f"surau-ilham/{name}"] = {"width": big, "height": round(im.height * big / im.width),
                                       "small": im.width > WIDTHS[0]}


def main(d):
    d = Path(d)
    OUT.mkdir(parents=True, exist_ok=True)
    m = {}
    vfull = logo(d, "Vertical_FullColour_LightBG")
    hfull = logo(d, "Horizontal_FullColour_LightBG")
    W, H = 2400, 1500

    # Cover: vertical logo on Sand
    c = Image.new("RGBA", (W, H), SAND + (255,))
    place(c, vfull, W / 2, H / 2, h=H * 0.56)
    save("cover", c, m)

    # Reversed: horizontal logo on Navy, tonal pattern at the edges (as on the business card front)
    pat = Image.open(d / "pattern-navy.svg.png").convert("RGBA").crop((0, 0, W, H))
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse((W * 0.18, H * 0.05, W * 0.82, H * 0.95), fill=255)
    mask = ImageChops.invert(mask.filter(ImageFilter.GaussianBlur(160)))
    c = Image.new("RGBA", (W, H), NAVY + (255,))
    c.paste(pat, (0, 0), mask)
    place(c, logo(d, "Horizontal_FullColour_LightBG", WHITE), W / 2, H / 2, w=W * 0.5)
    save("reversed", c, m)

    # Logo pack: nine versions on the backgrounds the file guide pairs them with
    tiles = [("Horizontal_FullColour_LightBG", None, WHITE), ("Horizontal_FullColour_LightBG", WHITE, NAVY),
             ("Horizontal_FullColour_LightBG", NAVY, SAND),
             ("Vertical_FullColour_LightBG", None, WHITE), ("Vertical_FullColour_LightBG", WHITE, NAVY),
             ("Vertical_FullColour_LightBG", WHITE, INK),
             ("Symbol_OneColour_Black", NAVY, WHITE), ("Symbol_OneColour_Black", WHITE, NAVY),
             ("Symbol_OneColour_Black", (0, 0, 0), PAPER)]
    gap, cols = 12, 3
    tw, th = (W - gap * (cols + 1)) // cols, (H - gap * 4) // 3
    c = Image.new("RGBA", (W, H), (217, 211, 197, 255))
    cache = {}
    for i, (base, col, bg) in enumerate(tiles):
        key = (base, col)
        if key not in cache:
            cache[key] = hfull if (base.startswith("Horizontal") and col is None) else \
                vfull if (base.startswith("Vertical") and col is None) else logo(d, base, col)
        x, y = gap + (i % cols) * (tw + gap), gap + (i // cols) * (th + gap)
        c.paste(Image.new("RGBA", (tw, th), bg + (255,)), (x, y))
        lw, lh = (tw * 0.66, th * 0.34) if base.startswith("Horizontal") else \
                 (tw * 0.5, th * 0.62) if base.startswith("Vertical") else (tw * 0.3, th * 0.52)
        place(c, cache[key], x + tw / 2, y + th / 2, h=lh, w=lw)
    save("logo-pack", c, m)

    # Pattern: dawn line on Paper, the light-item pattern from the stationery
    p = Image.open(d / "pattern-paper.svg.png").convert("RGBA").crop((0, 0, W, H))
    save("pattern", p, m)

    # Profile icon, as supplied (1024 px), on Paper
    icon = Image.open(d / "SIR3_Logo_ProfileIcon_Navy_1024px.png").convert("RGBA")
    c = Image.new("RGBA", (1600, 1600), PAPER + (255,))
    disc = Image.new("L", icon.size, 0)
    ImageDraw.Draw(disc).ellipse((0, 0, icon.width - 1, icon.height - 1), fill=255)
    icon.putalpha(ImageChops.multiply(icon.getchannel("A"), disc))
    place(c, icon, 800, 800, w=880)
    save("profile-icon", c, m)

    # Primary horizontal lockup on white
    c = Image.new("RGBA", (W, H), WHITE + (255,))
    place(c, hfull, W / 2, H / 2, w=W * 0.62)
    save("primary", c, m)

    # Client logo for the homepage marquee: primary horizontal lockup, transparent, full colour
    cl = hfull.resize((1200, round(hfull.height * 1200 / hfull.width)), Image.LANCZOS)
    cl.save(ROOT / "src/static/assets/clients/surau-ilham.png", optimize=True)
    cf = ROOT / "content/clients.json"
    clients = json.loads(cf.read_text())
    clients["surau-ilham"] = {"width": cl.width, "height": cl.height,
                              "source": "Logo Pack/SVG/SIR3_Logo_Horizontal_FullColour_LightBG.svg"}
    cf.write_text(json.dumps(clients, indent=2) + "\n")

    f = ROOT / "content/images.json"
    data = json.loads(f.read_text())
    data = {k: v for k, v in data.items() if not k.startswith("surau-ilham/")}
    data.update(m)
    f.write_text(json.dumps(data, indent=1) + "\n")
    print(sorted(m))


if __name__ == "__main__":
    main(sys.argv[1])
