# Brief: one unit of *Maggid Meisharim* (check the Hebrew against the scan, translate)

Work folder: `C:\Users\ezrab\Ezra Brandt\Claude\judaica\maggid-meisharim`. Python: `py -3.13` (add `-I` for the
scripts that read images). Put `sys.stdout.reconfigure(encoding="utf-8")` in every snippet that prints Hebrew.
Write a Python script to a file with the Write tool before you run it; do not put Windows paths in a bash heredoc.

**Do not** run `scripts/build_site.py`, do not edit `scripts/config.py`, do not use git, do not use the network.
Other agents can work on other pages at the same time: touch only the files of your unit.

## The book

Joseph Karo (1488–1575), *Maggid Meisharim*: the notes of what his heavenly *maggid* (the Mishnah in person, also
"the Matronita", "the mother") said to him at night, mostly on Sabbath eves, arranged by the weekly portions. Hebrew
and Zoharic Aramaic, mixed. The speaker is the maggid, in the first person, to Karo ("you"); some entries open with
Karo's own words ("I ate little … and I slept …"). Base text: **Vilna 1875** (University of Toronto copy), two columns,
body in Rashi script, headings and first words in square type.

- `data/pages/pNNN.jpg`: the scan, NNN = the **printed page** (p001 title, p003 the publisher's preface, p004–p104
  text; odd pages carry a Hebrew leaf letter, even pages an Arabic number). About 2534 × 3248 px.
- `data/sefaria/he_merged.json`: a typed text from Sefaria (Torat Emet / Hebrew Wikisource), 45 sections by
  portion, of an edition that is not named. It is **only a draft**: it opens abbreviations, changes spellings, has
  `(חסר)` marks, and lacks parts of the print (the whole of "אזהרות ותקונים וסייגים", the prefaces).
  `py -3.13 scripts/find.py "phrase"` finds a phrase in it (section.paragraph and the word position);
  `py -3.13 scripts/typed.py SEC PAR [FIRSTWORD LASTWORD]` prints a paragraph or a word range of it.
- `data/he/pNNN.txt`: the checked text, one file for each printed page. You make these.
- **The model of the finished work:** read first `data/he/p004.txt`, `data/he/p006.txt`, `data/en/part-02.en.txt`,
  `data/en/part-02.notes.json`. The errors of the typed text are more than spelling: whole words are garbled
  (`הד רבושא` for `חד לבושא`), and a paragraph of it can open with a label that is not in the print.

## Step 1: the Hebrew, from the scan

1. `py -3.13 -I scripts/crops.py data/work/<unit>/crops pNNN` makes reading bands of a page, enlarged 1.5 times:
   `pNNN_R01`, `_R02` … (right column, top to bottom), then `pNNN_L01` … (left column), about 10 for a column.
   **The right column is read first.** A band has about 7 printed lines; its last line is the first line of the
   next band. The script prints the page pixels of every band. For a page or a heading that is not in two columns
   (the preface, a heading over both columns): `py -3.13 -I scripts/crops.py data/work/<unit>/crops wide pNNN`
   makes full-width strips `pNNN_W01` …. Read **at most 6 pictures in one message**. Read every band: the pairs
   ג/נ, ה/ח/ת, ס/ש/צ, ט/ע are not safe at a smaller size.
2. Read every line of the scan. Where the typed text has the passage, use it as the draft and correct it to what
   is printed, word by word: the print's spelling, its abbreviations (`הקב"ה`, `וכו'`, `טמיר'`), its word order.
   Where the typed text has nothing, type the passage from the scan. Never "correct" a word from memory or from
   sense. If a word is not clear, enlarge it: `py -3.13 -I scripts/zoom.py data/work/<unit>/z.png pNNN:x0,y0,x1,y1`
   (page pixels, 2×; take the y range from the output of crops.py, never from a guess). If the print itself is wrong, keep it and give it a ⚠ note in the English.
   Rashi script: take care with ס and ם, ה and ח, ב and כ, ד and ר, ז and ו, and with final letters.
3. Punctuation: the print has raised points (`·`), colons (`:`) and round brackets. Write the raised point as a
   full stop `.`; keep the colons and the brackets. Add no commas. A raised point that stands in the middle of a
   phrase or at a line end with no pause in the sense (a printer's space filler) is dropped.
4. File format of `data/he/pNNN.txt`:
   - line 1: `@ N` (the printed page number; for an odd page the number, not the leaf letter); the text starts on
     line 2, with no empty line between;
   - `# פרשת בראשית` for a heading in square type that stands on its own line (as printed), with an empty line
     before and after. A heading that the print breaks over two lines is one `#` line. A sub-heading under it, in smaller square
     type, is a second `#` line. A signature on its own line is a row;
   - an **empty line = a row break**. **One row = one printed paragraph**: the print ends a paragraph with a colon
     and starts the next on a new line with a first word in large square type (`אור`, `הלא`, `ודע`). A large
     square word in the middle of a line, after a colon (`השמר`, `יפה`, `ודע`), also starts a new row. An item of a
     numbered list (`א`, `ב`, `ג` …) is a row. The lines inside a row need not be the printed lines: write a row as
     a few long lines or as one line.
   - A row ends only where the next row or a heading starts. A colon in the middle of a line, with no large square
     word after it, does **not** end the row: the text after it (a `(חסר)` note, a closing remark in brackets, a
     colophon) belongs to the same row, to the last colon before the next row or heading. A year or a date in
     large square type before `אור` (`שנת הרצו אור ליום …`) is the start of the row, not a heading. A portion name
     in large square type at the start of a line (`פרשת וירא אור ליום …`) is a `#` heading line, and the row starts
     after it.
   - A row can run over a page end: then the page file ends in the middle of the row and the next page file goes
     on (no empty line at the page end). When the page ends with the end of a paragraph, the file ends with one
     empty line. The catchword under the last line is not text.
   - Do not write the running head (`מגיד משרים`, `פרשת …`) or the page number.
5. **Your pages and the unit borders.** Your task text gives your pages, FIRST to LAST. You own every row that
   **starts** on one of your pages, to its end, also when it ends on the page after LAST. You do not own the top of
   page FIRST when it is the end of a row that started before (the unit before you writes it). So:
   - page FIRST: write `data/work/<unit>/pFIRST.body.txt`: from the first row or heading that starts on the page
     (a large square word after a colon, or a heading), to the page end. No `@ N` line.
   - the pages between: `data/he/pNNN.txt` in full.
   - page LAST: `data/he/pLAST.txt` in full.
   - page LAST+1: write `data/work/<unit>/pNEXT.head.txt`: line 1 `@ N`, then the end of the row that runs over
     from page LAST, to its closing colon, then one empty line. If page LAST ends with the end of a paragraph, the
     file has only the `@ N` line. Make the bands of page LAST+1 to read this (only the top of its right column
     is needed, more if the row is long).
   - If page FIRST starts with a new row or a heading at its very top, the body file is the whole page.
6. **Sentence marks.** In every row of more than about 60 Hebrew words, put the mark `¦` at the end of each sentence
   or sense unit of about 20–60 words (after a raised point where the sense ends, or before `ועוד`, `ודע`, `ולכן`,
   `והא`, `ותו` and the like where the print has no point). Write it directly after the last letter or stop of
   the sentence, then a space: `… עמך.¦ הלא …`. Put the same number of marks, at the matching places, in the
   English block of the row. A script takes the marks out and makes the sentence view from them; they are not
   part of the text. Rows of fewer than 60 words get no mark.
7. List in your report every place where the typed text differs from the print in more than spelling or an
   abbreviation (a word missing, another word, a `(חסר)` that the print fills or also has).

## Step 2: translate

One English block for each Hebrew unit (a heading or a row) that you own, in the order of the print, in
`data/work/<unit>/en.txt`, blocks divided by one empty line (the pilot wrote `data/en/part-NN.en.txt`; a unit of the
full run does not: the parts are cut later, at the headings of the weekly portions). The number of blocks must
equal the number of units that you own.

- **Style:** close, literal, academic English; keep the order of the clauses where English allows; no paraphrase,
  no smoothing of hard places. Plain modern words ("you", not "thou"). Hebrew and Aramaic are translated alike; do
  not mark the change of language.
- **Fixed forms:** `ה' עמך וכו'` = "The Lord is with you, etc."; `הקב"ה` = "the Holy One, blessed be He";
  `סמאל ונחש` = "Samael and the serpent"; `יצה"ר` = "the evil inclination"; the sefirot by name (Keter, Ḥokhmah,
  Binah, Ḥesed, Gevurah, Tiferet, Netsaḥ, Hod, Yesod, Malkhut); `שכינתא` = "the Shekhinah"; `רזא` = "secret"
  ("the secret of …"); `מתיבתא` = "academy"; `אור ליום שבת` = "On the eve of the Sabbath day" (the night before).
  Dates stay as written ("the 22nd of First Adar"), with the year opened in square brackets when the print gives
  it in letters, by the month when it is known (`ז' לאדר שנת ש'` = "the 7th of Adar, the year 300 [1540]"; with
  no month, "[1539/40]").
- **Biblical and rabbinic phrases:** give the reference in square brackets after the phrase: `[Isa 17:6]`,
  `[Sanhedrin 94a]`, `[Mishnah Avot 4:11]`, `[Zohar, Bereshit]`. Abbreviations of the Bible books as in
  `scripts/verses.py`. **Check every reference against the text on disk, never from memory:** write
  `data/work/<unit>/refs.txt` (lines `Isa 17:6 <the Hebrew words>`; `B: <phrase>` searches the Bavli) and run
  `py -3.13 scripts/verses.py data/work/<unit>/refs.txt`; for other works
  `py -3.13 scripts/find_phrase.py FOLDER "phrase"` (folders of
  `C:\Users\ezrab\Ezra Brandt\Claude\judaica\corpora\sefaria`: Tanakh, Mishnah, Bavli, Yerushalmi, "Midrash Rabbah",
  "Midrash Aggadah", "Mishneh Torah", Kabbalah (Zohar and Tikkunei Zohar: no leaf numbers, search by phrase),
  Halakhah (Tur, Beit Yosef), Siddur). A reference that you cannot check: leave it out, or say in a ⚠ note that
  it is not checked. Two shared words do not prove a reference.
- **A word play, a changed letter of a verse, a gematria:** say it in the bracket.
- Round brackets of the print stay round brackets. Words that you add for sense stand in square brackets.
- **Titles of books** in italics with asterisks: `*Beit Yosef*`, `*Zohar*`. Names: Maimonides, Alfasi (the Rif),
  R. Asher (the Rosh), R. Simeon bar Yoḥai, Solomon Molkho. Honorifics are translated.
- **Notes:** `⚠n` in the English, numbered 1, 2, 3 … through your unit in order, and
  `data/work/<unit>/notes.json`: `{"1": {"he": "<the Hebrew words>", "note": "<the note>"}, …}`. Use a note for: an
  uncertain rendering; a printed word that seems wrong; a gap that the print marks; a place where the typed text
  has other words than the print, when the difference changes the sense ("The typed text (Sefaria) reads X."). Notes
  are short and plain. Do not write a note only to say that all is well.

## Step 3: check yourself

- Count: blocks in the English = units in the Hebrew that you own (your body file, your full pages, your head
  file). The number of `¦` in each English block = the number in its Hebrew row.
- Every `⚠n` has a note and every note has a call; numbers run 1…n in order.
- Read your English once against the Hebrew, row by row, for dropped clauses.

## Report (your last message)

Plain text, short: (1) the number of units and of notes, and the Hebrew words of each page; (2) **every heading in your pages**, in
order, each with its page, its number in your list of units (1 = your first unit) and its words as printed, and
say which of them open a new weekly portion or a new book (against sub-headings such as a date or a topic); (3)
for each weekly portion or book in your pages: an English title and a one-sentence summary of what your pages
have of it; (4) the count of references checked, and any that failed; (5) the differences between the
typed text and the print (Step 1.6), and which sections and paragraphs of the typed text your pages cover;
(6) anything you could not settle; (7) anything in this brief that was wrong or not clear.
