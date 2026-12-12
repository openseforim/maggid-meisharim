"""Find a phrase in the typed (Sefaria) text.  py -3.13 scripts/find.py "phrase" ["phrase" ...]"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
t = json.load(open(Path(__file__).resolve().parents[1] / "data/sefaria/he_merged.json", encoding="utf-8"))["text"]
for q in sys.argv[1:]:
    n = 0
    for i, sec in enumerate(t):
        for j, p in enumerate(sec):
            x = re.sub(r"<[^>]+>", " ", p)
            for m in re.finditer(re.escape(q), x):
                n += 1
                if n <= 4:
                    print(f"[{i}.{j} @word {len(x[:m.start()].split())}/{len(x.split())}]", x[max(0, m.start()-50):m.end()+80])
    print("==", q, n)
