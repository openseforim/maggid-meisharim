"""Enlarge single words of page images, stacked in one picture, to settle a doubtful reading.

  py -3.13 -I scripts/zoom.py OUT.png p039:300,615,700,675 p041:700,235,960,280 ...   (stem:x0,y0,x1,y1 in page px; 2x)
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
parts = []
for a in sys.argv[2:]:
    stem, box = a.split(":")
    im = Image.open(ROOT / "data" / "pages" / f"{stem}.jpg").convert("L")
    c = im.crop(tuple(int(v) for v in box.split(",")))
    parts.append(c.resize((c.width * 2, c.height * 2), Image.LANCZOS))
W = max(p.width for p in parts)
H = sum(p.height + 12 for p in parts)
out = Image.new("L", (W, H), 255)
y = 0
for p in parts:
    out.paste(p, (0, y))
    y += p.height + 12
out.save(sys.argv[1])
print(out.size)
