"""Search the Sefaria files on disk for a Hebrew phrase (letters only, no vowels) and print where it stands.

  py -3.13 scripts/find_phrase.py FOLDER[,FOLDER] "phrase" ["phrase" ...]
  FOLDER: a folder of corpora/sefaria (Bavli, Mishnah, "Midrash Rabbah", "Midrash Halakhah", ...), or a file in one.
A phrase may hold '|' between alternatives. Matching ignores yod and vav, so plene and defective spellings agree.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
COR = Path(__file__).resolve().parents[2] / "corpora" / "sefaria"


def plain(s):
    s = re.sub(r"<[^>]+>|&[a-z]+;", " ", s)
    s = re.sub("[־׀׃]", " ", s)
    s = re.sub("[֑-ׇ]", "", s)
    s = re.sub(r"[^א-ת ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def loose(s):
    return re.sub("[יו]", "", plain(s))


def walk(x, path):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, list):
        for i, y in enumerate(x):
            yield from walk(y, path + [i + 1])
    elif isinstance(x, dict):
        for k, y in x.items():
            yield from walk(y, path + [k])


files = []
for name in sys.argv[1].split(","):
    p = COR / name
    files += sorted(p.rglob("*.json")) if p.is_dir() else [p]
for phrase in sys.argv[2:]:
    alts = [loose(a) for a in phrase.split("|")]
    hits = []
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        for path, s in walk(d.get("text", []), []):
            t = loose(s)
            if any(a in t for a in alts):
                hits.append(f"{f.stem} {'.'.join(str(v) for v in path)}: {plain(s)[:160]}")
    print(f"== {phrase}: {len(hits)} hit(s)")
    for h in hits[:6]:
        print("  ", h)
