"""Running heads of all pages in a few pictures, to map the sections to the pages.
py -3.13 -I scripts/heads.py   ->  data/work/heads_NNN.png (16 pages each, with the page file number at the left)"""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
pages = sorted((ROOT / "data" / "pages").glob("p*.jpg"))
W, H = 1500, 96
for s in range(0, len(pages), 16):
    sheet = Image.new("L", (W + 80, H * 16), 255)
    d = ImageDraw.Draw(sheet)
    for k, p in enumerate(pages[s:s + 16]):
        im = Image.open(p)
        strip = im.crop((0, 60, im.width, 60 + round(H * im.width / W))).resize((W, H), Image.LANCZOS)
        sheet.paste(strip, (80, k * H))
        d.text((6, k * H + 40), p.stem, fill=0)
    sheet.save(ROOT / "data" / "work" / f"heads_{s + 1:03d}.png")
print("done")
