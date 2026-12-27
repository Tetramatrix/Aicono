"""Generate the Aicono Open Graph card (docs/og-card.png, 1200x630).

The card that shipped in ab6dc2e was the chrome of a card with every content
layer missing: no headline, no wordmark, no screenshot, and no pixel above
luminance 200. This script exists so that failure cannot pass silently again:
it refuses to start without a font and the source screenshot, and it reopens
its own output and asserts that real light text pixels landed on the canvas.

It lives outside docs/ on purpose: docs/ is the published Pages root, so a
script kept there would be served as public text.

Usage:
    python tools/gen_og_image.py [screenshot.png]

The screenshot defaults to docs/aicono_windows.png.
"""

import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps

REPO = Path(__file__).resolve().parents[1]
DOCS = REPO / "docs"
OUT = DOCS / "og-card.png"

# Palette from docs/index.html CSS custom properties.
BG = (14, 15, 17)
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
    """A soft purple radial glow: one gradient, scaled up."""
    gradient = Image.radial_gradient("L").resize((radius * 2, radius * 2), Image.BICUBIC)
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    layer.paste(
        Image.new("RGBA", gradient.size, (*PURPLE_DIM, 255)),
        (center[0] - radius, center[1] - radius),
        gradient.point(lambda v: 26 * (255 - v) // 255),
    )
    return layer


def logo_mark(path: Path, box: int) -> Image.Image:
    """Crop the wordmark tile down to its visible mark and scale it to box."""
    src = Image.open(require(path, "logo")).convert("RGB")
    flat = Image.new("RGB", src.size, src.getpixel((0, 0)))
    mask = ImageChops.difference(src, flat).convert("L").point(lambda v: 255 if v > 28 else 0)
    bbox = mask.getbbox()
    if not bbox:
        raise SystemExit(f"logo has no visible content to crop: {path}")
    return ImageOps.contain(src.crop(bbox), (box, box), Image.LANCZOS)


def screenshot_card(path: Path, size: tuple[int, int]) -> Image.Image:
    """The screenshot inside a rounded purple frame."""
    cw, ch = size
    border = 3
    inner = (cw - border * 2, ch - border * 2)
    shot = ImageOps.fit(
        Image.open(require(path, "screenshot")).convert("RGB"), inner, Image.LANCZOS
    )
    shot_mask = Image.new("L", inner, 0)
    ImageDraw.Draw(shot_mask).rounded_rectangle([0, 0, inner[0] - 1, inner[1] - 1], 11, fill=255)

    card = Image.new("RGB", size, PURPLE_DIM)
    card.paste(shot, (border, border), shot_mask)

    card_mask = Image.new("L", size, 0)
    ImageDraw.Draw(card_mask).rounded_rectangle([0, 0, cw - 1, ch - 1], RADIUS, fill=255)
    framed = Image.new("RGBA", size, (0, 0, 0, 0))
    framed.paste(card, (0, 0), card_mask)
    return framed


def build(shot_path: Path) -> Image.Image:
    canvas = Image.new("RGBA", (W, H), (*BG, 255))
    canvas.alpha_composite(glow((W, H), (1010, 90), 320))
    draw = ImageDraw.Draw(canvas)

    # Wordmark row.
    canvas.paste(logo_mark(DOCS / "logo-3.png", 40), (MARGIN, 58))
    draw.text((MARGIN + 52, 61), "Aicono", font=font(FONT_SEMI, 30), fill=TEXT)

    # Headline: a plain line and an accent serif italic line, as on the site.
    draw.text((MARGIN, 148), "Clean desktop.", font=font(FONT_BOLD, 62), fill=TEXT)
    draw.text((MARGIN, 218), "Zero effort.", font=font(FONT_SERIF_ITALIC, 62), fill=PURPLE)

    # Supporting line.
    sub = (
        "AI classifies your desktop, folders, Git, logs, music archives, "
        "Polymarket, Installed apps and open windows into boards you can review and reopen."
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
        draw.rounded_rectangle([x, 470, x + tw + 30, 502], 16, outline=(58, 62, 70), width=1)
        draw.text((x + 15, 479), label, font=chip_font, fill=MUTED)
        x += tw + 44

    draw.text((MARGIN, 560), "Windows  |  Linux  |  macOS", font=font(FONT_REG, 17), fill=(90, 95, 104))

    # Screenshot on the right.
    card = screenshot_card(shot_path, (500, 402))
    canvas.paste(card, (614, 132), card)
    return canvas.convert("RGB")


def verify(path: Path) -> None:
    image = Image.open(path)
    if image.size != (W, H):
        raise SystemExit(f"bad size {image.size}, expected {(W, H)}")
    # Count pixels whose darkest channel is above 200: white or near white text.
    red, green, blue = image.convert("RGB").split()
    min_channel = ImageChops.darker(ImageChops.darker(red, green), blue)
    light = sum(min_channel.histogram()[201:])
    if light < 2000:
        raise SystemExit(f"only {light} light pixels: the card has no text layer")
    print(f"ok: {path.name} {image.size[0]}x{image.size[1]}, {light} light pixels")


def main(argv: list[str]) -> None:
    shot = Path(argv[1]) if len(argv) > 1 else DOCS / "aicono_windows.png"
    build(shot).save(OUT, "PNG", optimize=True)
    verify(OUT)


if __name__ == "__main__":
    main(sys.argv)
