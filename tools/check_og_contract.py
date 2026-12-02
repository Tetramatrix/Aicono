"""Local contract check for the Aicono preview metadata.

Fails when the two page heads drift apart, when the card they point at is
missing or not the size they declare, when the card has no text pixels, when the
manifest disagrees with the icons on disk, or when the image sitemap lists
something the page does not display.

Every one of those was a real regression that was caught by hand:
  * an empty card with zero light pixels
  * a generator writing a filename nothing read
  * two page heads with different tag sets
  * a manifest listing the card as a 1200x630 launcher icon

Usage:
    python tools/check_og_contract.py [docs-dir]

Exits 0 when the contract holds, 1 with one line per problem otherwise. This is
a local check on purpose: no workflow, no runner minutes.
"""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageChops

REPO = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "support.html")
IMAGE_URL_TAGS = ("og:image", "og:image:secure_url", "twitter:image")
CARD_SIZE = (1200, 630)
LIGHT_MIN = 2000
SITEMAP_NS = {
    "s": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "i": "http://www.google.com/schemas/sitemap-image/1.1",
}


def head_tags(text):
    pattern = r'<meta\s+(?:property|name)="((?:og|twitter):[^"]+)"\s+content="([^"]*)"'
    return {m.group(1): m.group(2) for m in re.finditer(pattern, text)}


def light_pixels(path):
    red, green, blue = Image.open(path).convert("RGB").split()
    darkest = ImageChops.darker(ImageChops.darker(red, green), blue)
    return sum(darkest.histogram()[201:])


def image_sources(text):
    return {
        src.split("?")[0].lstrip("./")
        for src in re.findall(r'<img[^>]*\ssrc="([^"]+)"', text, re.I)
        if not re.match(r"https?://", src)
    }


def check(docs):
    errors = []
    heads, texts = {}, {}
    for page in PAGES:
        path = docs / page
        if not path.is_file():
            errors.append(f"{page}: missing")
            continue
        texts[page] = path.read_text(encoding="utf-8")
        heads[page] = head_tags(texts[page])

    for page, tags in heads.items():
        for tag in IMAGE_URL_TAGS:
            if tag not in tags:
                errors.append(f"{page}: missing {tag}")

    if len(heads) == len(PAGES):
        first, rest = PAGES[0], PAGES[1:]
        base = heads[first]
        for page in rest:
            only_base = sorted(set(base) - set(heads[page]))
            only_page = sorted(set(heads[page]) - set(base))
            if only_base:
                errors.append(f"heads differ: {first} has {', '.join(only_base)} that {page} lacks")
            if only_page:
                errors.append(f"heads differ: {page} has {', '.join(only_page)} that {first} lacks")
        urls = {page: {tag: tags[tag] for tag in IMAGE_URL_TAGS if tag in tags} for page, tags in heads.items()}
        distinct = {url for page_urls in urls.values() for url in page_urls.values()}
        if len(distinct) > 1:
            errors.append(f"image tags disagree across pages: {sorted(distinct)}")
        else:
            for page, page_urls in urls.items():
                if len(set(page_urls.values())) > 1:
                    errors.append(f"{page}: og:image, secure_url and twitter:image differ")

    card = None
    url = heads.get(PAGES[0], {}).get("og:image")
    if url:
        if not url.startswith("https://"):
            errors.append(f"og:image is not an absolute https URL: {url}")
        name = url.split("?")[0].rstrip("/").rsplit("/", 1)[-1]
        card = docs / name
        if not card.is_file():
            errors.append(f"og:image points at a file that does not exist: {name}")
            card = None

    if card:
        with Image.open(card) as image:
            size = image.size
            if size != CARD_SIZE:
                errors.append(f"{card.name}: {size[0]}x{size[1]}, expected {CARD_SIZE[0]}x{CARD_SIZE[1]}")
        declared = (
            heads[PAGES[0]].get("og:image:width"),
            heads[PAGES[0]].get("og:image:height"),
        )
        if declared[0] and declared[1]:
            if (int(declared[0]), int(declared[1])) != size:
                errors.append(f"declared {declared[0]}x{declared[1]} but the file is {size[0]}x{size[1]}")
        light = light_pixels(card)
        if light < LIGHT_MIN:
            errors.append(f"{card.name}: only {light} light pixels, the card has no text layer")

    manifest_path = docs / "manifest.webmanifest"
    if not manifest_path.is_file():
        errors.append("manifest.webmanifest: missing")
    else:
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except ValueError as exc:
            errors.append(f"manifest.webmanifest: does not parse ({exc})")
            manifest = {}
        for icon in manifest.get("icons", []):
            src = docs / icon.get("src", "")
            if not icon.get("src") or not src.is_file():
                errors.append(f"manifest icon is missing on disk: {icon.get('src')}")
                continue
            match = re.fullmatch(r"(\d+)x(\d+)", icon.get("sizes", ""))
            if not match:
                continue
            declared = (int(match.group(1)), int(match.group(2)))
            actual = Image.open(src).size
            if actual != declared:
                errors.append(f"manifest icon {src.name}: declares {declared[0]}x{declared[1]}, file is {actual[0]}x{actual[1]}")
            if declared[0] != declared[1]:
                errors.append(f"manifest icon {src.name}: {declared[0]}x{declared[1]} is not square")

    for page, text in texts.items():
        for tag in re.findall(r"<link\b[^>]*>", text):
            rel = re.search(r'rel="([^"]+)"', tag)
            href = re.search(r'href="([^"]+)"', tag)
            sizes = re.search(r'sizes="(\d+)x(\d+)"', tag)
            if not (rel and href and sizes) or rel.group(1) not in ("icon", "apple-touch-icon"):
                continue
            if href.group(1).startswith(("http://", "https://")):
                continue
            target = docs / href.group(1).split("?")[0]
            if not target.is_file():
                errors.append(f"{page}: {rel.group(1)} points at a missing file: {href.group(1)}")
                continue
            declared = (int(sizes.group(1)), int(sizes.group(2)))
            actual = Image.open(target).size
            if actual != declared:
                errors.append(
                    f"{page}: {rel.group(1)} {target.name} declares {declared[0]}x{declared[1]}, file is {actual[0]}x{actual[1]}"
                )

    sitemap_path = docs / "sitemap.xml"
    shown = image_sources(texts.get(PAGES[0], ""))
    if not sitemap_path.is_file():
        errors.append("sitemap.xml: missing")
    else:
        try:
            tree = ET.fromstring(sitemap_path.read_text(encoding="utf-8"))
        except ET.ParseError as exc:
            errors.append(f"sitemap.xml: does not parse ({exc})")
            tree = None
        if tree is not None:
            for loc in tree.findall(".//i:loc", SITEMAP_NS):
                name = loc.text.rsplit("/", 1)[-1]
                if name not in shown:
                    errors.append(f"sitemap lists {name}, which the page never displays")
                if not (docs / name).is_file():
                    errors.append(f"sitemap lists {name}, which is not on disk")

    return errors


def main(argv):
    docs = Path(argv[1]) if len(argv) > 1 else REPO / "docs"
    if not docs.is_dir():
        print(f"not a directory: {docs}")
        return 1
    errors = check(docs)
    if errors:
        print(f"og contract: {len(errors)} problem(s) in {docs}")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"og contract ok in {docs}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
