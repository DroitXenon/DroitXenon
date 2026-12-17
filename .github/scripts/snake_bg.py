"""Give the snake SVG a solid terminal-black, rounded background (it is transparent by default)."""
import re
import sys

path = sys.argv[1]
svg = open(path).read()
m = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([\d.]+) ([\d.]+)"', svg)
x, y, w, h = m.groups()
rect = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#0C0C0C"/>'
svg = re.sub(r"(<svg[^>]*>)", r"\1" + rect, svg, count=1)
open(path, "w").write(svg)
