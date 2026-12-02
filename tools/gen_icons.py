"""Generate the Aicono icon set in docs/: 32, 180, 192 and 512 square PNGs.

The set was first cut by a throwaway inline command, so it could not be rebuilt
or adjusted, and the failures it fixed were invisible to the repo: a 32x32 slot
pointing at the 1024x1024 poster, a 180x180 apple touch slot pointing at that
same 1.58 MB file, and no install icon for the manifest at all. This script
makes the reshape reproducible and keeps it from regressing silently. It refuses
to start without the poster, and it reopens every file it writes to assert the
size, the mark and the byte budget.

Source: docs/logo-3.png is a poster, not a logo tile. It carries a galaxy, a
hexagon cluster with app tiles, the AICONO wordmark and corner chrome. Scaled
whole to 32 px it is an unreadable smear, so the script crops the galaxy mark:
a square centred on the luminance centroid, CROP_FRACTION of the poster width,
which lands above the wordmark and below the chrome.

The 512 ships as a 256 colour indexed PNG. A nebula is the worst case for a
truecolour PNG and this one was 491 KB; indexed it is 173 KB with no visible
loss (PSNR 33 dB against the truecolour original, no banding at 1:1 or 2x).

Usage:
    python tools/gen_icons.py [poster.png]

The poster defaults to docs/logo-3.png.
"""

import sys
from pathlib import Path

from PIL import Image

REPO = Path(__file__).resolve().parents[1]
DOCS = REPO / "docs"
SOURCE = DOCS / "logo-3.png"

# Side of the crop as a fraction of the poster width, and the luminance floor
# used to find the mark's centre. Both were picked by eye: 0.45 keeps the
# galaxy tight, 0.55 and 0.65 drag in hexagon fragments that read as noise at
# 32 px.
CROP_FRACTION = 0.45
CENTROID_FLOOR = 90

# name, pixels, indexed, byte budget, minimum bright pixels, minimum colours.
# The budgets are the regression guard: the two files this replaced were 1,581,647
# bytes (touch icon) and 490,601 bytes (512), and neither number is plausible.
TARGETS = [
    ("icon-32.png", 32, False, 20_000, 10, 32),
    ("apple-touch-icon.png", 180, False, 120_000, 200, 128),
    ("icon-192.png", 192, False, 140_000, 200, 128),
    ("icon-512.png", 512, True, 250_000, 1_500, 200),
]


def require(path: Path, what: str) -> Path:
    if not path.is_file():
        raise SystemExit(f"missing {what}: {path}")
    return path


def luminance_centroid(src: Image.Image) -> tuple[int, int]:
    """Weighted centre of everything brighter than the background."""
    grey = src.convert("L")
    px = grey.load()
    width, height = grey.size
    sx = sy = weight = 0
    for y in range(0, height, 4):
        for x in range(0, width, 4):
            value = px[x, y]
            if value > CENTROID_FLOOR:
                sx += x * value
                sy += y * value
                weight += value
    if not weight:
        raise SystemExit(f"no mark found above luminance {CENTROID_FLOOR}")
    return sx // weight, sy // weight


def crop_mark(src: Image.Image) -> Image.Image:
    """The galaxy mark as a square, without the wordmark or the corner chrome."""
    side = int(src.width * CROP_FRACTION)
    cx, cy = luminance_centroid(src)
    box = (cx - side // 2, cy - side // 2, cx + side // 2, cy + side // 2)
    if box[0] < 0 or box[1] < 0 or box[2] > src.width or box[3] > src.height:
        raise SystemExit(f"crop {box} falls outside the {src.size[0]}x{src.size[1]} poster")
    mark = src.crop(box)
    if mark.width != mark.height:
        raise SystemExit(f"crop is not square: {mark.size}")
    return mark


def build(mark: Image.Image, pixels: int, indexed: bool) -> Image.Image:
    icon = mark.resize((pixels, pixels), Image.LANCZOS)
    if indexed:
        icon = icon.quantize(256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
    return icon


def bright_pixels(image: Image.Image) -> int:
    """Pixels whose darkest channel is above 200: the nebula's white core."""
    red, green, blue = image.convert("RGB").split()
    from PIL import ImageChops

    darkest = ImageChops.darker(ImageChops.darker(red, green), blue)
    return sum(darkest.histogram()[201:])


def validate(image: Image.Image, name: str, pixels: int, min_bright: int, min_colours: int) -> None:
    """Reject a bad icon while it is still in memory, before anything is written."""
    if image.size != (pixels, pixels):
        raise SystemExit(f"{name}: {image.size[0]}x{image.size[1]}, expected {pixels}x{pixels}")
    bright = bright_pixels(image)
    if bright < min_bright:
        raise SystemExit(f"{name}: only {bright} bright pixels, the mark is missing")
    colours = len(image.convert("RGB").getcolors(maxcolors=1 << 20) or [])
    if colours < min_colours:
        raise SystemExit(f"{name}: only {colours} colours, the mark was flattened")


def verify_file(path: Path, pixels: int, budget: int) -> None:
    """Reopen what was just written and check the file, not the object it came from."""
    if not path.is_file():
        raise SystemExit(f"nothing written: {path}")
    image = Image.open(path)
    image.load()
    if image.size != (pixels, pixels):
        raise SystemExit(f"{path.name}: {image.size[0]}x{image.size[1]}, expected {pixels}x{pixels}")
    size = path.stat().st_size
    if size > budget:
        raise SystemExit(f"{path.name}: {size} bytes, over the {budget} byte budget")
    print(f"ok: {path.name:22} {pixels}x{pixels}  {size // 1024:>4} KB  {bright_pixels(image):>5} bright pixels")


def main(argv: list[str]) -> None:
    source = Path(argv[1]) if len(argv) > 1 else SOURCE
    src = Image.open(require(source, "poster")).convert("RGB")
    mark = crop_mark(src)
    print(f"source {source.name} {src.size[0]}x{src.size[1]}, mark crop {mark.size[0]}px")
    # Validate every size first, so a bad poster cannot leave a half written set
    # behind: an earlier version saved icon-32 and only then failed on the mark.
    built = []
    for name, pixels, indexed, budget, min_bright, min_colours in TARGETS:
        icon = build(mark, pixels, indexed)
        validate(icon, name, pixels, min_bright, min_colours)
        built.append((name, icon, pixels, budget))
    for name, icon, pixels, budget in built:
        out = DOCS / name
        icon.save(out, "PNG", optimize=True)
        verify_file(out, pixels, budget)


if __name__ == "__main__":
    main(sys.argv)
