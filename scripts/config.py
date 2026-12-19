"""Settings of the Maggid Meisharim reader, used by build_site.py and make_scans.py."""

SHORT = "Karo, Maggid Meisharim"
TITLE_HE = "מגיד משרים"
TITLE_HTML = "Joseph Karo, <i>Maggid Meisharim</i>"
SUBTITLE = ("The Preacher of Righteousness: the night-time words of the heavenly maggid to the author of the "
            "Shulḥan Arukh, with an English translation")
EDITION = "Vilna 1875"
SCAN_NAME = "the scan of the University of Toronto copy (archive.org)"
NOTES_HEAD = ""
REST = ""
FN_SEQ = set()

# Page files: data/pages/pNNN.jpg = printed page NNN (p001 title, p003 the publisher's preface, p004-p104 text; odd
# pages carry a Hebrew leaf letter, even pages an Arabic number). The archive.org scan has the two sides of every
# leaf in reversed order: even page n = image n+5, odd page n = image n+3 (scripts/reorder_pages.py).
PAGES_DIR = "data/pages"
IA = "https://archive.org/details/sefermagidmeshar00karouoft"


def scan_url(stem):
    """The page in the archive.org viewer (its leaves count from 0)."""
    n = int(stem[1:4])
    # the item has three image sets, so the reader needs the file name after the item name; without it the
    # page part of the address is dropped
    return f"{IA}/sefermagidmeshar00karouoft/page/n{(n + 5 if n % 2 == 0 else n + 3) - 1}/mode/1up"


def _pages(a, b):
    return [f"p{i:03d}" for i in range(a, b + 1)]


# number: (title, subtitle, page files). 'p004-2' = the page up to its 2nd paragraph break; 'p004+2' = from it.
PARTS = {
    1: ("The publisher's preface",
        "Isaac ben Samuel Binga of Jerusalem mourns his children, who died in a plague, finds comfort in the "
        "admonitions of the maggid and brings the book to print; a short sermon on Ecclesiastes 7:29",
        ["p003", "p004-2"]),
    2: ("Admonitions, corrections and fences",
        "Eighteen rules of conduct (thought, prayer, food and wine, anger, modesty), short rebukes of the maggid, "
        "and three long entries: the promise that Karo will be burned for the sanctification of the Name, the "
        "rebuke \"as a father to a son\" after he overslept, and the teaching of \"his mother\" on eating, the "
        "Sabbath, fasting and transmigration",
        ["p004+2"] + _pages(5, 6) + ["p007-3"]),
}

ABOUT = """Joseph Karo (1488–1575), the author of the <i><a href="https://www.sefaria.org/Beit_Yosef">Beit Yosef</a></i> and the <i><a href="https://www.sefaria.org/Shulchan_Arukh%2C_Orach_Chayim">Shulḥan Arukh</a></i>, wrote down
for some decades what a heavenly speaker, his <i>maggid</i>, said to him at night: the Mishnah in person, who
rebukes him, promises him greatness and a martyr's death, and teaches him secrets of the Torah. The notes are in
Hebrew and in the Aramaic of the <i><a href="https://www.sefaria.org/Zohar">Zohar</a></i>. They were printed after his death (Lublin 1646 and Venice 1649),
and later arranged by the weekly portions. This reader gives the text of the Vilna 1875 print beside a close
English translation."""

# The paragraph "About this text" at the top of each part page ({pages}, {edition}, {scan_name} are filled in).
PART_ABOUT = """Pp. {pages} ({edition}). One row is one heading or one passage. The print sets a whole chapter as
one paragraph; the rows here end at a colon of the print (its strong stop), chosen by the editor. Boxes marked "p. N"
in the Hebrew show where a printed page begins; they link to {scan_name}, and the <b>Scan</b> button at the top shows
the page beside the text. References in <span class="ref">[gray brackets]</span> are the translator's; the author's own
square brackets are given as parentheses in the English. <a class="warn" href="#notes">⚠</a> marks an uncertain
rendering or reading. The Hebrew was checked against the scan line by line; spelling and abbreviations are as printed."""

BACKGROUND_BLURB = ""

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> the print of Vilna 1875 (104 pp., two columns, the body in Rashi script). Scan: the copy of
the University of Toronto on <a href="https://archive.org/details/sefermagidmeshar00karouoft">archive.org</a>
(public domain). In that scan the two sides of every leaf stand in reversed order; the page links here go to the
right image.</li>
<li><b>Checked against the scan:</b> every page was read from the scan. The typed text that is online (<a href="https://www.sefaria.org/Maggid_Meisharim">Sefaria</a>,
from <a href="http://www.toratemetfreeware.com/online/f_01180.html">Torat Emet</a> and Hebrew Wikisource; its edition is not named) served as a draft where it has the passage. It
lacks the prefaces and the "Admonitions, corrections and fences", and it differs from the print in many words.
Spelling and abbreviations here are as printed; a reading that looks wrong is kept and has a ⚠ note.</li>
<li><b>Rows:</b> one row for each printed paragraph; an item of a numbered list is a row.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>English.</b> Close to the Hebrew and the Aramaic, and literal. The verses and the passages of the Talmud and
the Midrash that the phrases come from are identified in gray brackets, each compared with the text of the verse
or passage; a reference opens the passage from Sefaria.</li>
<li><b>Uncertain renderings and readings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>

<h2>Studies and translations</h2>
<ul>
<li>R. J. Z. Werblowsky, <i>Joseph Karo: Lawyer and Mystic</i> (Oxford 1962): the main study, with long passages
in English. In copyright; not used here.</li>
<li>K. Skaist (trans.), Y. Bar Lev (ed.), <i>A Maggid (Preacher) of Righteousness</i> (2009): a printed English
translation. In copyright; not used here.</li>
</ul>"""

WORK = {"schema": 1, "slug": "maggid-meisharim", "order": 29, "kind": "translation",
        "title": "Joseph Karo, *Maggid Meisharim*", "short_title": "*Maggid Meisharim*", "title_he": TITLE_HE,
        "author": "Joseph Karo (1488–1575)",
        "source_lang": "Hebrew and Aramaic",
        "status_label": "Complete · the whole Vilna 1875 print (pp. 3–104): the preface, the Admonitions, the Torah portions, the Prophets and the Writings",
        "start": "part-01.html", "start_label": "The publisher's preface",
        "summary": "The mystical diary of the author of the Shulḥan Arukh: what his heavenly maggid said to him "
                   "at night, with an English translation.",
        "base_edition": {"label": "Vilna 1875; scan of the University of Toronto copy (archive.org)",
                         "scan_url": IA,
                         "scan_rights": {"name": "public domain"}},
        "method": "Hebrew and English in aligned rows; Hebrew read from the scan, with the typed text of Sefaria "
                  "as a draft.",
        "cite": "Joseph Karo, *Maggid Meisharim*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/maggid-meisharim/", "repo": "https://github.com/openseforim/maggid-meisharim", "doi": "10.5281/zenodo.25419233",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}

# Parts from 3 on: made by scripts/assemble.py from the work of the unit agents (data/parts.json).
import json as _json
from pathlib import Path as _Path
_pj = _Path(__file__).resolve().parents[1] / "data" / "parts.json"
if _pj.exists():
    for _k, _v in _json.loads(_pj.read_text(encoding="utf-8")).items():
        PARTS[int(_k)] = (_v["title"], _v["subtitle"], _v["stems"])
