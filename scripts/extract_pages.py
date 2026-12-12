"""Page images from the archive.org JP2 zip of the Vilna 1875 print: data/pages/pNNN.jpg (NNN = image number,
0001 in the zip = p001), full size, greyscale.   py -3.13 -I scripts/extract_pages.py
Also a contact sheet of small pictures: data/work/sheet_<first>.jpg (20 pages each)."""
import io
import sys
import zipfile
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
ZIP = ROOT.parent / "openseforim-scans" / "scans" / "karo-maggid-meisharim" / "vilna1875_jp2.zip"
OUT = ROOT / "data" / "pages"
WORK = ROOT / "data" / "work"
OUT.mkdir(parents=True, exist_ok=True)
WORK.mkdir(parents=True, exist_ok=True)

z = zipfile.ZipFile(ZIP)
names = sorted(n for n in z.namelist() if n.lower().endswith(".jp2"))
print(len(names), "images", flush=True)
thumbs = []
for i, n in enumerate(names, 1):
    out = OUT / f"p{i:03d}.jpg"
    if out.exists():
        im = Image.open(out)
    else:
        im = Image.open(io.BytesIO(z.read(n))).convert("L")
        im.save(out, quality=85)
    if i % 10 == 0 or i == 1:
        print(i, n.rsplit("/", 1)[-1], im.size, flush=True)
    t = im.copy()
    t.thumbnail((300, 420))
    thumbs.append(t)
for s in range(0, len(thumbs), 20):
    sheet = Image.new("L", (5 * 300, 4 * 420), 255)
    for k, t in enumerate(thumbs[s:s + 20]):
        sheet.paste(t, ((k % 5) * 300, (k // 5) * 420))
    sheet.save(WORK / f"sheet_{s + 1:03d}.jpg", quality=80)
print("done")
