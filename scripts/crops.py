"""Reading bands of a page of the Vilna 1875 scan (two columns, Rashi script), enlarged 1.5 times.

  py -3.13 -I scripts/crops.py OUTDIR pNNN [pNNN ...]          column bands: pNNN_R01 .. (right column, top to
                                                                bottom; read it first), then pNNN_L01 ..
  py -3.13 -I scripts/crops.py OUTDIR wide pNNN [y0 y1]         full-width strips pNNN_W01 .. (for a page or a
                                                                heading that is not in two columns), at scan size
A band is 300 page pixels high (about 7 printed lines) with 30 px more at its lower edge, so the last line of a band
is the first line of the next. The script prints the page y range of every band (for zoom.py)."""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
args = sys.argv[2:]
H, S = 300, 1.5
if args[0] == "wide":
    stem = args[1]
    im = Image.open(ROOT / "data" / "pages" / f"{stem}.jpg").convert("L")
    y0, y1 = (int(args[2]), int(args[3])) if len(args) > 3 else (0, im.height)
    k, y = 0, y0
    while y < y1:
        k += 1
        im.crop((0, y, im.width, min(y + 400 + 40, im.height))).save(out / f"{stem}_W{k:02d}.png")
        print(f"{stem}_W{k:02d}.png y {y}-{y + 440}")
        y += 400
else:
    for stem in args:
        im = Image.open(ROOT / "data" / "pages" / f"{stem}.jpg").convert("L")
        w, h = im.size
        for side, (x0, x1) in (("R", (w // 2 - 40, w - 60)), ("L", (60, w // 2 + 40))):
            k, y = 0, 120
            while y < h - 150:
                k += 1
                c = im.crop((x0, y, x1, min(y + H + 30, h)))
                c.resize((int(c.width * S), int(c.height * S)), Image.LANCZOS).save(out / f"{stem}_{side}{k:02d}.png")
                print(f"{stem}_{side}{k:02d}.png x {x0}-{x1} y {y}-{y + H + 30}")
                y += H
