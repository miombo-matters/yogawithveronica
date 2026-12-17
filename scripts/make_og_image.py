"""Make assets/og-image.jpg, the 1200x630 picture shown when the site is shared.

Run from the repo root:
    uv run --no-project --with pillow python scripts/make_og_image.py

Fonts (Fraunces and Nunito Sans, as on the site) are downloaded from the
Google Fonts repository into .font-cache/ (git-ignored) on first run.
"""

import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PHOTO = ROOT / "assets" / "veronica.jpg"
OUT = ROOT / "assets" / "og-image.jpg"
FONT_DIR = ROOT / ".font-cache"
FONTS = {
    "Fraunces.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/fraunces/Fraunces%5BSOFT,WONK,opsz,wght%5D.ttf",
    "NunitoSans.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/nunitosans/NunitoSans%5BYTLC,opsz,wdth,wght%5D.ttf",
}

# Site colours (style.css :root)
CREAM = "#FBF8F2"
NAVY = "#21344F"
BLUE = "#4E82CD"
MUTED = "#5C6672"
SAND = "#EAE3D5"
DAISY_BLUE = "#3F6FC0"
DAISY_CENTRE = "#F4A51F"

W, H = 1200, 630
S = 2  # draw at 2x, then downscale, for smooth edges

TITLE = ["Yoga with", "Veronica"]
TAGLINE = ["Welcoming yoga classes", "in South Edinburgh"]
URL = "yogawithveronica.co.uk"


def font(name, size, **axes):
    path = FONT_DIR / name
    if not path.exists():
        FONT_DIR.mkdir(exist_ok=True)
        urllib.request.urlretrieve(FONTS[name], path)
    f = ImageFont.truetype(str(path), size * S)
    # Set variable-font axes by name, e.g. wght=600, opsz=144
    names = {b"Weight": "wght", b"Optical size": "opsz", b"Optical Size": "opsz"}
    values = []
    for axis in f.get_variation_axes():
        key = names.get(axis["name"])
        values.append(axes.get(key, axis["default"]) if key else axis["default"])
    f.set_variation_by_axes(values)
    return f


def daisy(draw, cx, cy, size, petal, centre):
    """The site's daisy logo: six petals and a centre, from a 100-unit box."""
    k = size * S / 100
    x0, y0 = cx * S - 50 * k, cy * S - 50 * k
    for px, py, colour in [(50, 26, petal), (76, 42, petal), (76, 70, petal),
                           (50, 86, petal), (24, 70, petal), (24, 42, petal),
                           (50, 56, centre)]:
        r = 15 * k
        x, y = x0 + px * k, y0 + py * k
        draw.ellipse([x - r, y - r, x + r, y + r], fill=colour)


def main():
    img = Image.new("RGB", (W * S, H * S), CREAM)
    draw = ImageDraw.Draw(img)

    # Circular photo with a white ring and a thin sand outline
    d, cx, cy = 400, 880, 315
    photo = ImageOps.fit(Image.open(PHOTO).convert("RGB"), (d * S, d * S))
    mask = Image.new("L", photo.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, d * S - 1, d * S - 1], fill=255)
    ring = 10
    box = [(cx - d / 2 - ring) * S, (cy - d / 2 - ring) * S,
           (cx + d / 2 + ring) * S, (cy + d / 2 + ring) * S]
    draw.ellipse(box, fill="#FFFFFF", outline=SAND, width=2 * S)
    img.paste(photo, (int((cx - d / 2) * S), int((cy - d / 2) * S)), mask)

    # Text column on the left
    x = 90
    daisy(draw, x + 36, 138, 72, DAISY_BLUE, DAISY_CENTRE)
    title_font = font("Fraunces.ttf", 84, wght=600, opsz=144)
    y = 205
    for line in TITLE:
        draw.text((x * S, y * S), line, font=title_font, fill=NAVY)
        y += 92
    tag_font = font("NunitoSans.ttf", 34, wght=600)
    y += 26
    for line in TAGLINE:
        draw.text((x * S, y * S), line, font=tag_font, fill=MUTED)
        y += 46
    url_font = font("NunitoSans.ttf", 26, wght=700)
    draw.text((x * S, (y + 22) * S), URL, font=url_font, fill=BLUE)

    img.resize((W, H), Image.LANCZOS).save(OUT, quality=88, optimize=True, progressive=True)
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
