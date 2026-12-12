"""Join the work of the unit agents into the reader's files.   py -3.13 -I scripts/assemble.py LASTUNIT [check]

Reads, for the units u01 .. uLASTUNIT (4 pages each from p007; data/work/uNN/):
  pFIRST.body.txt, pNNN.txt (the pages after FIRST), pNEXT.head.txt, en.txt, notes.json
and data/parts_table.json: a list of parts from Part 3 on, in order:
  {"page": 7, "heading": "<the first words of the heading that opens the part>", "title": "...", "subtitle": "..."}
Writes: data/he/pNNN.txt (without the sentence marks), data/en/part-NN.en.txt, .notes.json, .fn.en.txt,
data/seg/part-NN.seg.json (the sentence cuts, from the marks ¦), data/parts.json (read by config.py).
With `check` it only counts and writes nothing. A row with unequal numbers of marks gets no sentence cuts."""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
W = ROOT / "data" / "work"
MARK = "¦"
last_unit = int(sys.argv[1])
check = "check" in sys.argv[2:]
FIRST_PAGE = 7


def unit_pages(k):
    a = FIRST_PAGE + 4 * (k - 1)
    return a, min(a + 3, 104)


def rd(p):
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def norm_marks(s):
    s = re.sub(r"[ \t]*¦[ \t]*", MARK + " ", s)
    return re.sub(r"¦ (?=\n|$)", MARK, s)


# ---- 1. the Hebrew pages, with marks ----
pages = {}  # page number -> text with marks (first line '@ N')
head7 = rd(W / "pilot" / "p007.head.txt").rstrip("\n") + "\n\n"
problems = []
for k in range(1, last_unit + 1):
    a, b = unit_pages(k)
    d = W / f"u{k:02d}"
    prev_head = head7 if k == 1 else rd(W / f"u{k - 1:02d}" / f"p{a:03d}.head.txt")
    if not prev_head.lstrip().startswith("@"):
        problems.append(f"u{k - 1:02d}: head file of p{a:03d} has no @ line")
    body = rd(d / f"p{a:03d}.body.txt")
    if body.lstrip().startswith("@"):
        body = body.lstrip().split("\n", 1)[1] if "\n" in body else ""
    ph = prev_head.rstrip("\n")
    # a head that is only '@ N': the body starts the page. Else the head ends a row: one empty line, then the body.
    pages[a] = ph + ("\n" if ph.count("\n") == 0 else "\n\n") + body.strip("\n") + ("\n\n" if body.endswith("\n\n") or not body.strip() else "\n")
    for n in range(a + 1, b + 1):
        t = rd(d / f"p{n:03d}.txt")
        if not t.lstrip().startswith("@"):
            t = f"@ {n}\n" + t
        pages[n] = t
    if b == 104:
        nh = d / "p105.head.txt"
        if nh.exists() and len(rd(nh).strip().splitlines()) > 1:
            problems.append("u25: text in p105.head.txt")
last_page = unit_pages(last_unit)[1]
# the last page of the run: a row can run over to the next unit's first page; its end is in the head file
tail = None
if last_page < 104:
    h = rd(W / f"u{last_unit:02d}" / f"p{last_page + 1:03d}.head.txt").split("\n", 1)
    tail = h[1].strip("\n") if len(h) > 1 else ""


def units_of(text):
    """(kind, text) of a page's lines; the caller joins a first 'p' to an open row of the page before."""
    out, para, open_end = [], [], False
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]  # the newline that ends the last line; a second one is an empty line = the row ends
    if lines and lines[0].startswith("@"):
        lines = lines[1:]
    starts_open = bool(lines and lines[0].strip() and not lines[0].lstrip().startswith("#"))
    for l in lines:
        s = l.strip()
        if not s:
            if para:
                out.append(["p", " ".join(para)]); para = []
        elif s.startswith("#"):
            if para:
                out.append(["p", " ".join(para)]); para = []
            out.append(["h", s.lstrip("#+ ").strip()])
        else:
            para.append(s)
    if para:
        out.append(["p", " ".join(para)]); open_end = True
    return out, starts_open, open_end


# ---- 2. units in order, each with the page where it starts; who owns it ----
units = []  # [kind, text with marks, start page]
open_row = False
for n in range(FIRST_PAGE, last_page + 1):
    us, starts_open, open_end = units_of(norm_marks(pages[n]))
    if n == FIRST_PAGE:
        # the pilot's part of p007: drop its units (they are in Part 2)
        pil, _, _ = units_of(norm_marks(head7))
        us = us[len(pil):]
        starts_open = False
    for i, (kind, t) in enumerate(us):
        if i == 0 and open_row and kind == "p" and starts_open:
            units[-1][1] += " " + t
        else:
            units.append([kind, t, n])
    open_row = open_end
if tail:
    units[-1][1] += " " + norm_marks(tail)

en, notes, owner = [], [], []
for k in range(1, last_unit + 1):
    a, b = unit_pages(k)
    d = W / f"u{k:02d}"
    blocks = [x.strip() for x in re.split(r"\n\s*\n", rd(d / "en.txt").strip()) if x.strip()]
    nj = json.loads(rd(d / "notes.json")) if (d / "notes.json").exists() else {}
    mine = [u for u in units if a <= u[2] <= b]
    if len(mine) != len(blocks):
        problems.append(f"u{k:02d}: {len(mine)} Hebrew units start on pp. {a}-{b}, {len(blocks)} English blocks")
    calls = [int(x) for x in re.findall(r"⚠(\d+)", "\n".join(blocks))]
    if sorted(set(calls)) != sorted(int(x) for x in nj):
        problems.append(f"u{k:02d}: note calls {sorted(set(calls))[:5]}.. against notes {sorted(int(x) for x in nj)[:5]}..")
    for x in blocks:
        en.append(norm_marks(x)); owner.append(k)
    notes.append(nj)
print(f"pages {FIRST_PAGE}-{last_page}: {len(units)} Hebrew units, {len(en)} English blocks")
for p in problems:
    print("PROBLEM", p)
if len(units) != len(en):
    for k in range(1, last_unit + 1):
        a, b = unit_pages(k)
        hs = [u for u in units if a <= u[2] <= b]
        es = [x for x, o in zip(en, owner) if o == k]
        if len(hs) != len(es):
            for i in range(max(len(hs), len(es))):
                print(f"  u{k:02d} {i + 1:3d}", (hs[i][0] + " " + hs[i][1][:45]) if i < len(hs) else "-", "|",
                      es[i][:55].replace("\n", " ") if i < len(es) else "-")
    sys.exit("counts differ: nothing written")

# ---- 3. parts ----
table = json.loads(rd(ROOT / "data" / "parts_table.json"))
starts = []
for row in table:
    hit = [i for i, u in enumerate(units) if u[0] == "h" and u[2] == row["page"] and u[1].replace(MARK, "").startswith(row["heading"])]
    if len(hit) != 1:
        if unit_pages(last_unit)[1] < row["page"]:
            break
        sys.exit(f"part heading not found once: p{row['page']} {row['heading']} ({len(hit)})")
    starts.append(hit[0])
if not starts or starts[0] != 0:
    sys.exit("the first part of the table must start at the first unit (p007, the Bereshit heading)")
heads = [(u[2], u[1]) for i, u in enumerate(units) if u[0] == "h"]
print(len(starts), "parts;", len(heads), "headings")
if check:
    for pg, h in heads:
        print(f"   p{pg:03d} {h[:70]}")
    sys.exit(0)

# clean pages
for n, t in pages.items():
    t = norm_marks(t).replace(MARK + " ", " ").replace(MARK, "")
    t = re.sub(r"[ \t]+\n", "\n", re.sub(r"  +", " ", t))
    (ROOT / "data" / "he" / f"p{n:03d}.txt").write_text(t, encoding="utf-8", newline="\n")
if tail is not None:
    # the open row at the end of the run: its end stands on the next page, which is not assembled yet
    (ROOT / "data" / "he" / f"p{last_page + 1:03d}.txt").write_text(
        f"@ {last_page + 1}\n" + norm_marks(tail).replace(MARK + " ", " ").replace(MARK, "") + "\n\n", encoding="utf-8", newline="\n")


def spec_of(i):
    """Page spec of the place where unit i starts: (page, number of paragraph breaks before it on the page)."""
    n = units[i][2]
    k = sum(1 for j in range(i) if units[j][2] == n)  # units that start on the page before unit i
    # a row that runs in from the page before also ends with a break on this page
    t = pages[n].split("\n")
    body = t[1:] if t and t[0].startswith("@") else t
    runs_in = bool(body and body[0].strip() and not body[0].lstrip().startswith("#")) and n != FIRST_PAGE and \
        any(units[j][2] < n for j in range(i)) and not _page_starts_row(n)
    return n, k + (1 if runs_in else 0)


def _page_starts_row(n):
    """True if the first text of page n starts a new row (the page before ended with a paragraph end)."""
    prev = pages.get(n - 1)
    if prev is None:
        return True
    return prev.rstrip(" \t").endswith("\n\n") or prev.rstrip("\n").split("\n")[-1].lstrip().startswith("#")


parts = {}
seg_dir = ROOT / "data" / "seg"
seg_dir.mkdir(exist_ok=True)
import hashlib  # noqa: E402
hh = lambda s: hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]
P7 = len(units_of(norm_marks(head7))[0])  # units of the pilot on p007 = paragraph breaks before the Bereshit heading
for pi, s in enumerate(starts):
    num = pi + 3
    e_ = starts[pi + 1] if pi + 1 < len(starts) else len(units)
    n0, k0 = spec_of(s)
    if n0 == FIRST_PAGE:
        k0 += P7
    stems = [f"p{n0:03d}+{k0}" if k0 else f"p{n0:03d}"]
    last_n = units[e_ - 1][2]
    # the part ends where the next one starts
    if e_ < len(units):
        n1, k1 = spec_of(e_)
        if n1 == FIRST_PAGE:
            k1 += P7
        end_pages = list(range(n0 + 1, n1)) + ([n1] if k1 else [])
        stems += [f"p{n:03d}" for n in end_pages[:-1]] if k1 else [f"p{n:03d}" for n in end_pages]
        if k1:
            if n1 == n0:
                sys.exit(f"part {num} starts and ends on p{n0:03d}: not supported; join it to a neighbour in the table")
            stems.append(f"p{n1:03d}-{k1}")
    else:
        stems += [f"p{n:03d}" for n in range(n0 + 1, last_page + 1)]
        if tail:
            stems.append(f"p{last_page + 1:03d}")
    # English and notes
    blocks, nj, seq, segs = [], {}, 0, {}
    for ui in range(s, e_):
        x, k = en[ui], owner[ui]
        def renum(m):
            global seq
            seq += 1
            nj[str(seq)] = notes[k - 1][m.group(1)]
            return f"⚠{seq}"
        seen = {}
        def renum2(m):
            if m.group(1) not in seen:
                seen[m.group(1)] = renum(m)
            return seen[m.group(1)]
        x = re.sub(r"⚠(\d+)", renum2, x)
        blocks.append(x)
    clean_blocks = [b.replace(MARK + " ", " ").replace(MARK, "") for b in blocks]
    clean_blocks = [re.sub(r"  +", " ", b) for b in clean_blocks]
    (ROOT / "data" / "en" / f"part-{num:02d}.en.txt").write_text("\n\n".join(clean_blocks) + "\n", encoding="utf-8", newline="\n")
    (ROOT / "data" / "en" / f"part-{num:02d}.notes.json").write_text(json.dumps(nj, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    (ROOT / "data" / "en" / f"part-{num:02d}.fn.en.txt").write_text("", encoding="utf-8")
    row = table[pi]
    parts[num] = {"title": row["title"], "subtitle": row["subtitle"], "stems": stems,
                  "marks": [[units[ui][1], blocks[ui - s]] for ui in range(s, e_)]}
(ROOT / "data" / "parts.json").write_text(json.dumps({str(k): {x: v[x] for x in ("title", "subtitle", "stems")} for k, v in parts.items()},
                                                      ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")

# ---- 4. sentence cuts: the rows as the build reads them, cut where the marks stood ----
sys.path.insert(0, str(ROOT / "scripts"))
import importlib  # noqa: E402
import config  # noqa: E402
importlib.reload(config)
import build_site  # noqa: E402
bad = 0
for num, p in parts.items():
    us, _ = build_site.parse_pages(p["stems"])
    ens = build_site.read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    if len(us) != len(p["marks"]) or len(ens) != len(us):
        sys.exit(f"part {num}: the build reads {len(us)} units / {len(ens)} blocks, the assembly has {len(p['marks'])}; stems {p['stems']}")
    rows = {}
    for i, ((kind, h), x, (hm, xm)) in enumerate(zip(us, ens, p["marks"]), 1):
        if kind != "p" or MARK not in hm:
            continue
        if hm.count(MARK) != xm.count(MARK):
            bad += 1
            print(f"part {num} row {i}: {hm.count(MARK)} Hebrew marks, {xm.count(MARK)} English: no sentence cuts")
            continue

        def cuts(clean, marked):
            """Offsets in `clean` of the places where the marks stood: match the text piece by piece."""
            out, pos = [], 0
            pieces = [re.sub(r"\s+", " ", s).strip() for s in marked.split(MARK)]
            flat = clean
            for piece in pieces[:-1]:
                for L in (25, 14, 8):  # a page mark of the build can stand inside the last words of the piece
                    key = piece[-L:]
                    j = flat.find(key, pos)
                    if j >= 0:
                        break
                if j < 0:
                    return None
                pos = j + len(key)
                out.append(pos)
            return out
        hc, xc = cuts(h, hm), cuts(x, xm)
        if hc is None or xc is None:
            bad += 1
            print(f"part {num} row {i}: a mark's place was not found in the built row: no sentence cuts")
            continue
        rows[f"u{i}"] = {"he": hh(h), "en": hh(x), "he_cuts": hc, "en_cuts": xc}
    (seg_dir / f"part-{num:02d}.seg.json").write_text(json.dumps({"part": num, "rows": rows}, ensure_ascii=False), encoding="utf-8", newline="\n")
    print(f"part {num:2d}: {len(us):3d} units, {len(rows):3d} rows with sentence cuts, pages {p['stems'][0]} .. {p['stems'][-1]}")
print("rows without cuts because of a fault:", bad)
