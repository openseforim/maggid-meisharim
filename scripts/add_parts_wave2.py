"""One-time: add the portions of wave 2 (printed pp. 39-70) to data/parts_table.json."""
import json
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "data" / "parts_table.json"
t = json.loads(p.read_text(encoding="utf-8"))
new = [
    (42, "פרשת יתרו מהדורא קמא", "Yitro",
     "Exodus 19:3–8 and \"we will do and we will hear\"; Jethro's report as proof that God is one; a rebuke for "
     "eating and drinking too much; the altar laws read as three kinds of love; the commandments of the two tablets in pairs"),
    (43, "פרשת משפטים מהדורא קמא", "Mishpatim",
     "The Hebrew slave read as the soul and the span of a man's life; the seven days of an illness; short entries on "
     "food and wine; the angel of Exodus 23; a message that the Turkish king will prevail over Edom"),
    (45, "פרשת תרומה מהדורא קמא", "Terumah and Tetsavveh",
     "Who brings the offering; the materials of the Tabernacle and Isaiah 59:20–21 read as the sefirot; the bread and "
     "wine of the Torah; the bells and pomegranates of the robe; Elijah after Havdalah; the Sabbath of Zakhor and the "
     "garments of the priests"),
    (46, "פרשת כי תשא מהדורא קמא", "Ki Tissa",
     "A call to repentance; \"Hew for yourself\"; the first and the second tablets; the half shekel; the shining face "
     "of Moses; rising at midnight; a promise that Karo will raise many disciples and that his books will be printed"),
    (48, "פרשה ויקהל מהדורא קמא", "Vayakhel",
     "First and last recensions. \"You shall kindle no fire\"; the fasts of Purim and Passover; the name Beit Yosef and "
     "limits on cups of wine; the commandments in the time to come; a commentary on the Scroll of Esther; praise from "
     "the heavenly academy for Karo's legal reasoning; rulings on immersion; how the ten sefirot come out of Ein Sof"),
    (55, "פרשת ויקרא מהדורא קמא", "Vayikra",
     "The eve of his daughter's wedding, with a promise of the Land of Israel and of martyrdom; the small alef; the "
     "degrees of prophecy; a death decree set aside; sacrifice and transmigrated souls; the renewal of ordination"),
    (57, "פרשת צו מהדורא קמא", "Tsav",
     "Entries of Nisan and of the nights of Passover: Leviticus 6:2–6 read by the sefirot; the Great Sabbath; Hallel; "
     "the seder plate and the four cups; a rebuke for wine; the lamb and the hyssop; on ritual slaughter; the seventh "
     "night; the faces of the Torah"),
    (63, "פרשת שמיני מהדורא קמא", "Shemini",
     "Why Aaron brought a calf after the golden calf; his anger and the prayer of Moses; why Nadab and Abihu died; "
     "the fire from heaven"),
    (64, "פרשת תזריע מהדורא קמא", "Tazria and Metsora",
     "Isaiah 66:1; the laws of the woman after birth and of leprosy read by the sefirot; transmigration; \"This shall "
     "be the law of the leper\" as the Shekhinah; the closing note of the first recension"),
    (66, "פרשת אחרי מות", "Aḥarei Mot",
     "Nadab and Abihu return in Phinehas; the Holy of Holies and Malkhut; the first portion of the second volume "
     "(Venice 1649)"),
    (69, "פרשת אמור", "Emor", "The start of the portion (the rest is in preparation)"),
]
have = {r["heading"] for r in t}
for page, heading, title, sub in new:
    if heading not in have:
        t.append({"page": page, "heading": heading, "title": title, "subtitle": sub})
p.write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(len(t), "rows")
