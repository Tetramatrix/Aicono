"""Generate the Aicono Open Graph card (docs/og-image.png, 1200x630).

The card that shipped in ab6dc2e was the chrome of a card with every content
layer missing: no headline, no wordmark, no screenshot, and zero pixels above
luminance 200. This script exists so that failure cannot pass silently again:
it refuses to write anything unless a font and the source screenshot are
present, and it re-opens its own output and asserts that real light text pixels
landed on the canvas.

It lives outside docs/ on purpose: docs/ is the published Pages root, so a
script kept there would be served as public text.

Usage:
    python tools/gen_og_image.py [screenshot.png]

The screenshot defaults to docs/aicono_windows.png. Paths may be relative to
docs/ or absolute.
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

REPO = Path(__file__).resolve().parents[1]
DOCS = REPO / "docs"
OUT = DOCS / "og-image.png"

# Palette from docs/index.html CSS custom properties.
BG = (14, 15, 17)
SURFACE = (20, 22, 25)
TEXT = (232, 234, 237)
MUTED = (138, 143, 152)
PURPLE = (167, 139, 250)
PURPLE_DIM = (120, 96, 200)

W, H = 1200, 630
MARGIN = 72
RADIUS = 16

FONT_BOLD = Path(r"C:\Windows\Fonts\segoeuib.ttf")
FONT_SEMI = Path(r"C:\Windows\Fonts\segoeuisl.ttf")
FONT_REG = Path(r"C:\Windows\Fonts\segoeui.ttf")
FONT_SERIF_ITALIC = Path(r"C:\Windows\Fonts\georgiai.ttf")


def require(path: Path, what: str) -> Path:
    if not path.is_file():
        raise SystemExit(f"missing {what}: {path}")
    return path


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(require(path, "font")), size)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int) -> list[str]:
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def glow(size: tuple[int, int], center: tuple[int, int], radius: int) -> Image.Image:
    """A soft purple radial glow, returned as an RGBA layer."""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    steps = 48
    for i in range(steps, 0, -1):
        r = radius * i // steps
        alpha = int(26 * (i / steps) ** 1.6)
        draw.ellipse(
            [center[0] - r, center[1] - r, center[0] + r, center[1] + r],
            fill=(*PURPLE_DIM, alpha),
        )
    return layer.filter(ImageFilter.GaussianBlur(38))


def logo_mark(path: Path, box: int) -> Image.Image:
    """Crop the wordmark tile down to its visible mark and scale it to box."""
    src = Image.open(require(path, "logo")).convert("RGB")
    corner = src.getpixel((0, 0))
    mask = Image.new("L", src.size, 0)
    px_src, px_mask = src.load(), mask.load()
    cw, ch = src.size
    for y in range(ch):
        for x in range(cw):
            p = px_src[x, y]
            if max(abs(p[0] - corner[0]), abs(p[1] - corner[1]), abs(p[2] - corner[2])) > 28:
                px_mask[x, y] = 255
    bbox = mask.getbbox()
    if not bbox:
        raise SystemExit(f"logo has no visible content to crop: {path}")
    mark = src.crop(bbox)
    return ImageOps.contain(mark, (box, box), Image.LANCZOS)


def screenshot_card(path: Path, size: tuple[int, int]) -> Image.Image:
    """Rounded, purple-framed screenshot on a surface plate, with a shadow."""
    cw, ch = size
    border = 3
    inner = (cw - border * 2, ch - border * 2)
    shot = ImageOps.fit(
        Image.open(require(path, "screenshot")).convert("RGB"), inner, Image.LANCZOS
    )
    mask = Image.new("L", inner, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, inner[0] - 1, inner[1] - 1], 11, fill=255)
    plate = Image.new("RGB", inner, SURFACE)
    plate.paste(shot, (0, 0), mask)

    card = Image.new("RGB", size, PURPLE_DIM)
    card.paste(plate, (border, border), mask)

    out = Image.new("RGBA", (cw + 80, ch + 80), (0, 0, 0, 0))
    shadow = Image.new("RGBA", out.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [40, 46, cw + 40, ch + 40], RADIUS, fill=(0, 0, 0, 170)
    )
    out.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(22)))
    rounded = Image.new("RGBA", size, (0, 0, 0, 0))
    card_mask = Image.new("L", size, 0)
    ImageDraw.Draw(card_mask).rounded_rectangle([0, 0, cw - 1, ch - 1], RADIUS, fill=255)
    rounded.paste(card, (0, 0), card_mask)
    out.alpha_composite(rounded, (40, 40))
    return out


def build(shot_path: Path) -> Image.Image:
    canvas = Image.new("RGBA", (W, H), (*BG, 255))
    canvas.alpha_composite(glow((W, H), (1010, 90), 300))
    canvas.alpha_composite(glow((W, H), (760, 610), 240))
    draw = ImageDraw.Draw(canvas)

    # Wordmark row.
    mark = logo_mark(DOCS / "logo-3.png", 40)
    canvas.paste(mark, (MARGIN, 58))
    draw.text((MARGIN + 52, 61), "Aicono", font=font(FONT_SEMI, 30), fill=TEXT)

    # Headline: a plain line and an accent serif italic line, as on the site.
    draw.text((MARGIN, 148), "Clean desktop.", font=font(FONT_BOLD, 62), fill=TEXT)
    draw.text((MARGIN, 218), "Zero effort.", font=font(FONT_SERIF_ITALIC, 62), fill=PURPLE)

    # Supporting line.
    sub = (
        "AI classifies your desktop, folders, Git, logs, music archives, "
        "Polymarket and open windows into boards you can review and reopen."
    )
    sub_font = font(FONT_REG, 21)
    y = 316
    for line in wrap(draw, sub, sub_font, 486):
        draw.text((MARGIN, y), line, font=sub_font, fill=MUTED)
        y += 31

    # Chips.
    chip_font = font(FONT_REG, 16)
    x = MARGIN
    for label in ("Free & portable", "Runs offline", "Rust + Tauri"):
        tw = draw.textlength(label, font=chip_font)
        draw.rounded_rectangle(
            [x, 470, x + tw + 30, 502], 16, outline=(58, 62, 70), width=1
        )
        draw.text((x + 15, 479), label, font=chip_font, fill=MUTED)
        x += tw + 44

    draw.text(
        (MARGIN, 560), "Windows  |  Linux", font=font(FONT_REG, 17), fill=(90, 95, 104)
    )

    # Screenshot on the right.
    card = screenshot_card(shot_path, (500, 402))
    canvas.paste(card, (614 - 40, 132 - 40), card)

    return canvas.convert("RGB")


def verify(path: Path) -> None:
    image = Image.open(path)
    if image.size != (W, H):
        raise SystemExit(f"bad size {image.size}, expected {(W, H)}")
    rgb = image.convert("RGB")
    px = rgb.load()
    light = sum(
        1
        for y in range(rgb.height)
        for x in range(rgb.width)
        if min(px[x, y]) > 200
    )
    if light < 2000:
        raise SystemExit(f"only {light} light pixels: the card has no text layer")
    print(f"ok: {path.name} {image.size[0]}x{image.size[1]}, {light} light pixels")


def main(argv: list[str]) -> None:
    shot = Path(argv[1]) if len(argv) > 1 else DOCS / "aicono_windows.png"
    if not shot.is_absolute():
        shot = (DOCS / shot) if (DOCS / shot).exists() else shot
    build(shot).save(OUT, "PNG", optimize=True)
    verify(OUT)


if __name__ == "__main__":
    main(sys.argv)
