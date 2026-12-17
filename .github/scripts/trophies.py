"""Recolor github-profile-trophy's matrix theme to the terminal palette and optionally drop trophies by title.

Reads the SVG on stdin and writes the result to stdout.
"""
import re
import sys

DROP = set()  # card titles to hide; ranks are filtered in the request instead
COLORS = {
    "#00ff00": "#3FB950",  # titles and rank letters
    "#00cc00": "#E6E6E6",  # descriptions
    "#002200": "#1C1C1C",  # progress track
    "#000000": "#0C0C0C",  # card background
    "#e1e4e8": "#2E2E2E",  # card border
    "#178600": "#2EA043",  # laurels
}
STEP = 118  # card width (110) plus margin (8)

svg = sys.stdin.read()
for old, new in COLORS.items():
    svg = re.sub(re.escape(old), new, svg, flags=re.I)

# Each trophy card is a nested <svg> starting at this exact indentation.
parts = re.split(r"(?=\n        <svg\n)", svg)
head, cards, tail = parts[0], parts[1:], ""
if cards:
    last = cards[-1]
    cut = last.rfind("</svg>", 0, last.rfind("</svg>"))  # end of the final card
    cards[-1], tail = last[: cut + len("</svg>")], last[cut + len("</svg>"):]

kept = [c for c in cards if not any(f">{name}</text>" in c for name in DROP)]
for i, card in enumerate(kept):
    kept[i] = re.sub(r'(\n          x=")\d+(")', rf"\g<1>{i * STEP}\2", card, count=1)

width = max(len(kept) * STEP - 8, 0)
head = re.sub(r'(width=")\d+(")', rf"\g<1>{width}\2", head, count=1)
head = re.sub(r'(viewBox="0 0 )\d+', rf"\g<1>{width}", head, count=1)

sys.stdout.write(head + "".join(kept) + tail)
