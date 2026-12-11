#!/usr/bin/env python3
"""Draw Klin's icons from the logo geometry in branding/klin-logo.svg (disc with an eye slit) into branding/icons/.

    python build/make-icons.py        (needs Pillow)

Makes icon16/32/48/64/128/256.png, about-logo(.png,@2x), klin.ico (16..256, for the program and documents).
The shape is drawn from the same numbers as the SVG (circle r45 at 50,50 minus the slit polygon), no SVG renderer needed.
"""
import pathlib
from PIL import Image, ImageDraw

OUT = pathlib.Path(__file__).resolve().parents[1] / "branding" / "icons"
LIME = (212, 255, 42, 255)
SLIT = [(14, 38), (50, 52), (86, 38), (86, 56), (50, 68), (14, 56)]

def draw(size, pad=0.0):
    k = 8; big = size * k
    m = Image.new("L", (big, big), 0)
    s = big * (1 - 2 * pad) / 100; o = big * pad
    d = ImageDraw.Draw(m)
    d.ellipse([o + 5 * s, o + 5 * s, o + 95 * s, o + 95 * s], fill=255)
    d.polygon([(o + x * s, o + y * s) for x, y in SLIT], fill=0)
    m = m.resize((size, size), Image.LANCZOS)
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0)); img.paste(Image.new("RGBA", (size, size), LIME), mask=m)
    return img

def main():
    OUT.mkdir(exist_ok=True)
    for n in (16, 32, 48, 64, 128, 256):
        draw(n).save(OUT / ("icon%d.png" % n))
    draw(192).save(OUT / "about-logo.png"); draw(384).save(OUT / "about-logo@2x.png")
    draw(256).save(OUT / "klin.ico", sizes=[(n, n) for n in (16, 32, 48, 64, 128, 256)])
    print("icons written to", OUT)

if __name__ == "__main__":
    main()
