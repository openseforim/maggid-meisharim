# Joseph Karo, *Maggid Meisharim* (`מגיד משרים`)

Hebrew and Aramaic text with an English translation of the mystical diary of Joseph Karo (1488–1575): what his
heavenly *maggid* said to him at night. Base text: the print of Vilna 1875.

<!-- top block: made by openseforim-kit/scripts/readme_top_block.py; edit work.json, not these lines -->
**[Read it at openseforim.org/maggid-meisharim](https://openseforim.org/maggid-meisharim/)**

- **Status:** Complete · the whole Vilna 1875 print (pp. 3–104): the preface, the Admonitions, the Torah portions, the Prophets and the Writings
- **Cite:** Joseph Karo, *Maggid Meisharim*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim, <https://openseforim.org/maggid-meisharim/>.
- **Found a mistake?** [Open an issue](https://github.com/openseforim/maggid-meisharim/issues) on this repository.
<!-- end of top block -->

## Status

| Part | Section | Printed pages | Status |
|---|---|---|---|
| 1 | The publisher's preface (Isaac ben Samuel Binga) | 3–4 | Published |
| 2 | Admonitions, corrections and fences | 4–7 | Published |
| — | The weekly portions from Bereshit on, and the entries on the Prophets and the Writings | 7–104 | In progress |

## Sources and method

- **Base text:** Vilna 1875 (104 pp., two columns, the body in Rashi script; public domain). Scan: the University
  of Toronto copy, [archive.org sefermagidmeshar00karouoft](https://archive.org/details/sefermagidmeshar00karouoft).
  In that scan the two sides of every leaf stand in reversed order. `scripts/reorder_pages.py` names the page images
  by the printed page (even page n = image n+5, odd page n = image n+3).
- **Hebrew:** read from the scan, page by page (`data/he/pNNN.txt`, NNN = the printed page). The typed text of
  Sefaria (from Torat Emet and Hebrew Wikisource; its edition is not named) is used as a draft where it has the
  passage. It lacks the prefaces and the Admonitions and differs from the print in many words; it is not in this
  repository (`gs://sefaria-export/json/Kabbalah/Other Kabbalah Works/Maggid Meisharim/`).
- **Rows:** one row for each printed paragraph; long rows are divided into sentences for the sentence view
  (`data/seg/`).
- **English:** by Claude (Anthropic), directed and reviewed by Ezra Brand (`data/en/`). Close and literal. References
  are checked against the Sefaria texts on disk; uncertain readings and renderings are marked `⚠n` and explained
  in `part-NN.notes.json`.
- **Agents:** `scripts/BRIEF.md` is the brief for one unit of four pages.
- **Site build:** `py -3.13 -I scripts/make_scans.py pNNN ...` and `py -3.13 -I scripts/build_site.py` (uses
  `../openseforim-site/tools/oslib.py`).

## Licence

Texts and translation: [CC BY-SA 4.0](LICENSE).

## For developers

The pages are built by GitHub Actions on every push and once a day (`.github/workflows/build.yml`, with the shared build kit [openseforim/kit](https://github.com/openseforim/kit)); `docs/*.html` and `docs/work.json` are not committed. To preview locally: `py -3.13 scripts/build_site.py` (needs the kit: `py -3.13 -m pip install -e ../openseforim-kit`).
