"""One time: put the page images in reading order under the printed page number.
The archive.org scan has the two sides of every leaf in reversed order. Printed page n (1 = title, 3 = preface,
4-104 = text; odd pages carry a Hebrew leaf letter, even pages an Arabic number): even n = image n+5, odd n = image n+3.
data/pages/pNNN.jpg (by image number) -> data/images/iNNN.jpg; data/pages/pNNN.jpg = printed page NNN."""
import shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
P, I = ROOT / "data" / "pages", ROOT / "data" / "images"
assert not I.exists(), "already done"
P.rename(I)
for f in I.glob("p*.jpg"):
    f.rename(I / ("i" + f.name[1:]))
P.mkdir()
for n in range(1, 106):
    src = I / f"i{n + 5 if n % 2 == 0 else n + 3:03d}.jpg"
    shutil.move(src, P / f"p{n:03d}.jpg")
print(len(list(P.glob("*.jpg"))), "pages;", sorted(f.name for f in I.glob("*.jpg")))
