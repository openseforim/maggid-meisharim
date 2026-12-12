"""Print a paragraph (or a word range of it) of the typed (Sefaria) text.
py -3.13 scripts/typed.py SEC PAR [FIRSTWORD LASTWORD]     (numbers from 0, as find.py prints them)"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
t = json.load(open(Path(__file__).resolve().parents[1] / "data/sefaria/he_merged.json", encoding="utf-8"))["text"]
sec, par = int(sys.argv[1]), int(sys.argv[2])
if par >= len(t[sec]):
    sys.exit(f"section {sec} has {len(t[sec])} paragraphs (0 to {len(t[sec]) - 1})")
w = re.sub(r"<[^>]+>", " ", t[sec][par]).split()
a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, len(w))
print(f"[{sec}.{par}: {len(w)} words; paragraphs in section {sec}: {len(t[sec])}]")
print(" ".join(w[a:b]))
