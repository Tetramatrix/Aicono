"""Rebuild docs/feed.xml from CHANGELOG.md.

The feed was first cut by a throwaway inline script, so the next release would
have meant rebuilding it by hand and hoping the item shape, the dates and the
descriptions came out the same. This script makes it reproducible: every dated
changelog entry becomes one item, newest first, in the shape the Sorana feed
uses (a "Aicono <version>" title, the releases page as link, a non permalink
guid, an RFC 822 pubDate at midnight +0100, and a prose description).

Descriptions are composed from each entry's own bullets: the emoji and the
capitalised title are dropped, the detail sentence is kept and joined in the
order the changelog lists them. That way the feed cannot claim more than the
changelog records. Two things adjust the result:

  * a legacy asterisk bullet keeps its sentence but loses a leading category
    word such as "Major:" or "Bugfix:";
  * COPY_FIXES holds the few phrases the feed states differently from the
    changelog, and every pair is asserted, so a changelog edit that moves the
    source phrase stops the generator instead of dropping the correction. Two
    kinds live there: a capability this brand does not ship (the changelog
    entry is history and is not rewritten), and a 1.0.x note that was a label
    rather than a sentence.

Entries without a date line (the 1.0.3 and 1.0.2 blocks at the end) are left
out: an RSS item needs a pubDate and the changelog does not give one.

Usage:
    python tools/make_feed.py           # rewrite docs/feed.xml
    python tools/make_feed.py --check   # exit 1 unless docs/feed.xml matches

The check compares the committed bytes, so a hand edit to the feed is a failure
until the changelog or COPY_FIXES explains it.
"""

import datetime
import re
import sys
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path
from xml.sax.saxutils import escape

REPO = Path(__file__).resolve().parents[1]
CHANGELOG = REPO / "CHANGELOG.md"
FEED = REPO / "docs" / "feed.xml"

SITE = "https://tetramatrix.github.io/Aicono/"
RELEASES = "https://github.com/Tetramatrix/Aicono/releases"
CHANNEL_DESC = (
    "Release notes for Aicono, the free portable AI desktop organizer that classifies and groups "
    "desktop icons, folders, Git repositories, logs, music archives, Polymarket markets and "
    "Installed apps into boards, built in Rust and Tauri."
)

#: Section headings that are structure, not a feature. Ampersands are compared
#: after unescaping, because the changelog writes them as a literal backslash.
SECTIONS = {
    "New Features",
    "Improvements & Changes",
    "Bug Fixes",
    "Security & Stability",
}
EMOJI = ("\U0001F195", "\U0001F504", "\U0001F41B", "\U0001F512")
CATEGORY_PREFIXES = (
    "major",
    "new",
    "bugfix",
    "bugfixes",
    "improvements",
    "improvement",
    "internal",
    "fixes",
    "fix",
    "update",
)
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTH_NAMES = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12,
}

#: version -> phrase pairs the feed states differently from the changelog.
#: A pair whose replacement is empty removes the sentence, and the description
#: is re-spaced afterwards. read_entries asserts every pair, so this cannot
#: drift silently from the changelog.
COPY_FIXES = {
    "1.1.1": [
        # No chat: the budget claim names only the canvas call.
        ("while a chat or canvas call waited", "while a canvas call waited"),
        # No memory store: the per brand folders claim names settings and audit only.
        ("Settings, memory and audit history", "Settings and audit history"),
    ],
    "1.1.0": [
        # Plain language questions are answered by the chat stack, which this build omits.
        (
            "Plain language questions over a Git history, a log stream, a market snapshot or "
            "a listening archive. ",
            "",
        ),
    ],
    # The 1.0.x blocks were written as terse notes, not release copy: a dropped
    # category word, an internal package name, an upstream build hash and three
    # versions sharing one fragment all read badly once they become feed items.
    "1.0.11-1.0.13": [
        ("Icon placement.", "Fixed icon placement on the desktop."),
    ],
    "1.0.10": [
        ("Pith-sdk batch size.", "Fixed the batch size used with the Pith SDK."),
    ],
    "1.0.9": [
        ("Ssl certificate.", "Fixed an SSL certificate problem."),
    ],
    "1.0.8": [
        # "Bugfix: Grid-points" names the canvas grid without saying what broke.
        ("Grid-points.", "Fixed the grid points on the canvas."),
        ("Splash screen freeze.", "Fixed a freeze on the splash screen."),
        (
            "Model Manager select and activate model.",
            "Fixed selecting and activating a model in the Model Manager.",
        ),
    ],
    "1.0.7": [
        ("Update Llama.cpp b8272.", "Updated the bundled Llama.cpp build."),
        ("Llama.cpp support for AMD GPU.", "Llama.cpp now supports AMD GPUs."),
        # "Bugfix :" on both lines, so these were defects, not new features.
        ("Built-in model organize function.", "Fixed the built-in model's organize run."),
        ("Smaller binary.", "The build is smaller."),
        # The changelog writes "( bugfixes" with a stray space.
        ("( bugfixes", "(bugfixes"),
    ],
    "1.0.4-1.0.6": [
        (
            "Bugfix Model Manager on-prem and cloud model activation.",
            "Fixed model activation in the Model Manager for on premise and cloud models.",
        ),
    ],
}

BACKSLASH_AMP = chr(92) + "&"
EM_DASH = chr(8212)
EN_DASH = chr(8211)


def rfc822(year, month, day):
    """Midnight on that date in central Europe, the shape both feeds use."""
    moment = datetime.date(year, month, day)
    return "%s, %02d %s %04d 00:00:00 +0100" % (
        WEEKDAYS[moment.weekday()],
        day,
        MONTHS[month - 1],
        year,
    )


def parse_date(head):
    match = re.search(r"(\d{2})\.(\d{2})\.(\d{2})", head)
    if match:
        return rfc822(2000 + int(match.group(3)), int(match.group(2)), int(match.group(1)))
    match = re.search(r"([A-Za-z]+)\s+(\d{1,2}),\s*(\d{4})", head)
    if match and match.group(1).lower() in MONTH_NAMES:
        return rfc822(int(match.group(3)), MONTH_NAMES[match.group(1).lower()], int(match.group(2)))
    return None


def parse_version(head):
    match = re.search(r"Version[:\s]+(.*)$", head)
    if not match:
        return None
    found = re.match(
        r"(\d+(?:\.\d+)+)(?:\s*-\s*(\d+(?:\.\d+)+))?",
        match.group(1).strip(),
    )
    if not found:
        return None
    return found.group(1) + ("-" + found.group(2) if found.group(2) else "")


def sentence(text):
    """One bullet as a plain sentence: no escape codes, no dashes, capitalised."""
    text = text.replace(BACKSLASH_AMP, "&")
    text = text.replace(" " + EM_DASH + " ", ", ").replace(" " + EN_DASH + " ", ", ")
    text = text.replace(EM_DASH, "-").replace(EN_DASH, "-")
    text = text.strip().rstrip(".")
    text = re.sub(r"\s+", " ", text)
    if not text:
        return ""
    return text[0].upper() + text[1:] + "."


def bullet_text(line):
    """The sentence a changelog line contributes, or an empty string."""
    raw = line.strip()
    for emoji in EMOJI:
        if raw.startswith(emoji):
            body = raw[len(emoji):].strip().replace(BACKSLASH_AMP, "&")
            if body in SECTIONS:
                return ""
            head, sep, detail = body.partition(": ")
            if sep and detail.strip():
                return sentence(detail)
            return sentence(body)
    if raw.startswith("* "):
        body = raw[2:].strip()
        head, sep, detail = body.partition(": ")
        if sep and head.strip().lower() in CATEGORY_PREFIXES:
            body = detail.strip()
        return sentence(body)
    return ""


def read_entries(text):
    """Every dated changelog entry as (version, pubDate, description)."""
    lines = text.splitlines()
    starts = [n for n, line in enumerate(lines) if line.startswith("\U0001F4C5 ")]
    entries = []
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        head = lines[start]
        published = parse_date(head)
        version = parse_version(head)
        if not published or not version:
            continue
        parts = []
        for line in lines[start + 1:end]:
            stripped = line.strip()
            if not stripped:
                continue
            if re.match(r"^Version", stripped) or stripped.startswith("Changelog:"):
                break
            piece = bullet_text(line)
            if piece:
                parts.append(piece)
        description = " ".join(parts).strip()
        if not description:
            raise SystemExit("entry %s has no bullets to describe it" % version)
        for old, new in COPY_FIXES.get(version, []):
            if old not in description:
                raise SystemExit(
                    "COPY_FIXES for %s no longer matches the changelog: %r" % (version, old)
                )
            description = description.replace(old, new)
        description = re.sub(r"\s{2,}", " ", description).strip()
        entries.append((version, published, description))
    if not entries:
        raise SystemExit("no dated entries found in %s" % CHANGELOG)
    return entries


def render(entries):
    """The feed document as bytes, so the check compares what git stores."""
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0">',
        "  <channel>",
        "    <title>Aicono releases</title>",
        "    <link>%s</link>" % SITE,
        "    <description>%s</description>" % escape(CHANNEL_DESC),
        "    <language>en-us</language>",
        "    <lastBuildDate>%s</lastBuildDate>" % entries[0][1],
    ]
    for version, published, description in entries:
        lines.append("    <item>")
        lines.append("      <title>Aicono %s</title>" % version)
        lines.append("      <link>%s</link>" % RELEASES)
        lines.append('      <guid isPermaLink="false">aicono-%s</guid>' % version)
        lines.append("      <pubDate>%s</pubDate>" % published)
        lines.append("      <description>%s</description>" % escape(description))
        lines.append("    </item>")
    lines.extend(["  </channel>", "</rss>"])
    return ("\n".join(lines) + "\n").encode("utf-8")


def validate(data):
    """Parse what we are about to write, so a bad payload never lands."""
    root = ET.fromstring(data)
    items = root.findall("./channel/item")
    if not items:
        raise SystemExit("feed has no items")
    for item in items:
        parsedate_to_datetime(item.findtext("pubDate"))
        if not (item.findtext("description") or "").strip():
            raise SystemExit("item %s has an empty description" % item.findtext("title"))
    return items


def main(argv):
    check_only = "--check" in argv[1:]
    entries = read_entries(CHANGELOG.read_text(encoding="utf-8"))
    data = render(entries)
    items = validate(data)

    if check_only:
        current = FEED.read_bytes() if FEED.exists() else b""
        if current != data:
            first = next(
                (n for n, (a, b) in enumerate(zip(current.splitlines(), data.splitlines())) if a != b),
                min(len(current.splitlines()), len(data.splitlines())),
            )
            print("docs/feed.xml is stale: it differs at line %d of %d" % (first + 1, len(items)))
            print("run: python tools/make_feed.py")
            return 1
        print("docs/feed.xml matches CHANGELOG.md (%d items)" % len(items))
        return 0

    FEED.write_bytes(data)
    print("wrote %s (%d items, newest %s)" % (FEED.relative_to(REPO), len(items), items[0].findtext("title")))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
