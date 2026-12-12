"""Sentence cuts for the long rows of the pilot parts 1-2, from the marked copies in data/work/pilot/seg/
(<part>-u<row>.he.marked.txt / .en.marked.txt: the row's text with ' ¦ ' at the sentence ends).
Writes data/seg/part-01.seg.json and part-02.seg.json.   py -3.13 -I scripts/pilot_seg.py"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_site as B  # noqa: E402

MARK = "¦"
hh = lambda s: hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]
SRC = ROOT / "data" / "work" / "pilot" / "seg"


def cuts(clean, marked):
    """Offsets in `clean` where the marks stood (the offset is after the space that the mark took)."""
    out, pos = [], 0
    pieces = marked.split(" " + MARK + " ")
    if " ".join(pieces) != clean:
        sys.exit("the marked text without its marks is not the row")
    for piece in pieces[:-1]:
        pos += len(piece)
        out.append(pos)
        pos += 1
    return out


for num, rows in ((1, [3]), (2, [34, 36, 38])):
    us, _ = B.parse_pages(B.PARTS[num][2])
    en = B.read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    out = {}
    for i in rows:
        h, x = us[i - 1][1], en[i - 1]
        hm = (SRC / f"part{num}-u{i}.he.marked.txt").read_text(encoding="utf-8")
        xm = (SRC / f"part{num}-u{i}.en.marked.txt").read_text(encoding="utf-8")
        hc, xc = cuts(h, hm), cuts(x, xm)
        assert len(hc) == len(xc), (num, i)
        out[f"u{i}"] = {"he": hh(h), "en": hh(x), "he_cuts": hc, "en_cuts": xc}
        print(f"part {num} row {i}: {len(hc) + 1} sentences")
    (ROOT / "data" / "seg" / f"part-{num:02d}.seg.json").write_text(
        json.dumps({"part": num, "rows": out}, ensure_ascii=False), encoding="utf-8", newline="\n")
