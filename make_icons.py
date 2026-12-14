"""Regenerate the app icons for this fork.

Uses the bundled Orbitron font (SIL Open Font License) and draws a simple,
original racing-inspired badge. No official Formula 1 logo/artwork is used.
Run: python3 make_icons.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
MASTER = 1024
FONT = ROOT / "src" / "fonts" / "orbitron-bold.ttf"


def lerp(a, b, t):
    return round(a + (b - a) * t)


def main():
    img = Image.new("RGBA", (MASTER, MASTER), (0, 0, 0, 255))
    draw = ImageDraw.Draw(img, "RGBA")

    # Dark vertical gradient.
    top, bottom = (32, 32, 44), (10, 10, 16)
    for y in range(MASTER):
        t = y / (MASTER - 1)
        color = tuple(lerp(top[i], bottom[i], t) for i in range(3)) + (255,)
        draw.line((0, y, MASTER, y), fill=color)

    # Racing stripe, angled up to the right.
    draw.polygon(
        [(-180, 760), (MASTER + 180, 210), (MASTER + 180, 425), (-180, 975)],
        fill=(225, 6, 0, 235),
    )
    draw.polygon(
        [(-180, 860), (MASTER + 180, 310), (MASTER + 180, 360), (-180, 910)],
        fill=(0, 0, 0, 45),
    )

    # Checkered flag strip along the bottom (original pattern, not F1 artwork).
    square = 64
    for i, x in enumerate(range(-square, MASTER + square, square)):
        y = MASTER - square
        draw.rectangle(
            (x, y, x + square, y + square),
            fill=(245, 245, 245, 235) if i % 2 == 0 else (16, 16, 24, 235),
        )

    font = ImageFont.truetype(str(FONT), 270)
    tiny = ImageFont.truetype(str(FONT), 66)
    cx, cy = MASTER / 2, MASTER / 2 - 20

    # Shadow + main wordmark.
    draw.text((cx + 9, cy + 9), "F1 TV", font=font, fill=(0, 0, 0, 170), anchor="mm")
    draw.text((cx, cy), "F1 TV", font=font, fill=(255, 255, 255, 255), anchor="mm")
    draw.text(
        (cx, 790),
        "unofficial · webos",
        font=tiny,
        fill=(255, 255, 255, 220),
        anchor="mm",
    )

    targets = (
        ("src/homebrew-icon.png", 512),
        ("src/largeIcon.png", 130),
        ("src/icon.png", 80),
    )
    for name, size in targets:
        img.resize((size, size), Image.Resampling.LANCZOS).save(
            ROOT / name, optimize=True
        )
        print(f"wrote {name} ({size}x{size})")


if __name__ == "__main__":
    main()
