"""One-time: add the portions and books of wave 3 (printed pp. 71-104) to data/parts_table.json."""
import json
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "data" / "parts_table.json"
t = json.loads(p.read_text(encoding="utf-8"))
for r in t:
    if r["heading"] == "פרשת אמור":
        r["subtitle"] = ("Entries on the portion, and a rule on prayer: the structure of the Amidah and the blessing "
                         "that was added at Yavneh")
new = [
    (71, "פרשת בהר סיני", "Behar",
     "When to say the passage of the incense; the secret of the lifting of the ashes; the release year and the six "
     "thousand years of the world; the counting of the Omer; a long rule of conduct for the study of the Mishnah, "
     "prayer, meat and wine"),
    (73, "פרשת בחקתי", "Beḥukkotai",
     "Praise of Karo for his study of the Mishnah; chapter 2 of Avot explained by the plain sense and then by the "
     "Kabbalah; the secret of the verse \"If you walk contrary to me\""),
    (74, "פרשת במדבר סיני", "Bemidbar",
     "Why the service passed from the firstborn to the Levites; why Israel was counted; the redemption of the firstborn"),
    (75, "פרשת שלח לך", "Shelaḥ, Koraḥ and Ḥukkat",
     "The sin of the spies and Caleb's answer; the garment that is all blue, and what Koraḥ wanted; the name YHWH in "
     "the human body; the red heifer; the brass serpent"),
    (76, "פרשת בלק", "Balak",
     "\"Open for me the gates of righteousness\"; questions on Numbers 22 and their answer by the sefirot"),
    (77, "פרשת פינחס", "Pinḥas",
     "Why Phinehas lived for ever; \"Phinehas is Elijah\"; Nadab and Abihu; Numbers 25:11–15 explained"),
    (78, "פרשת מטות ומסעי", "Mattot and Mas'ei",
     "A warning to keep every thought on the Torah, and a limit on wine; Psalm 91:13–14 on the lion and the asp; "
     "vows, journeys and inheritances; the ten martyrs and the sale of Joseph"),
    (81, "פרשת דברים", "Devarim",
     "A rebuke for sleeping late; Deuteronomy as the book of the lower Matronita"),
    (82, "פרשת ואתחנן", "Va'etḥannan",
     "The prayer of Moses to enter the Land read as a wish to rise above Binah; praise of Karo from the academy on high"),
    (83, "פרשת עקב", "Ekev",
     "Questions on Deuteronomy 7:12–15 and 9:4–18; on eating meat; a warning to study Kabbalah and to eat with holy thoughts"),
    (84, "פרשת ראה", "Re'eh",
     "Blessing and curse as things that can be seen (an entry of \"the time of the plague\"); a rebuke; the four "
     "humours; Gerizim and Ebal as a second Sinai"),
    (85, "פרשת שופטים", "Shofetim and Ki Tetse",
     "\"Justice, justice\" read by the sefirot; the captive woman as the evil inclination; levirate marriage and "
     "transmigration; the secret of the Sabbath meal; the mother bird and the nest; Elijah and Elisha"),
    (88, "פרשת כי תבא", "Ki Tavo",
     "The secret of the first fruits; a promise that Karo will print the Kesef Mishneh; a remedy for forgetting; the "
     "heifer whose neck is broken; the curses as reproof"),
    (91, "פרשת נצבים", "Nitsavim",
     "Why Israel entered the covenant again; Isaiah 52:10; the images of the prophets; customs for the Ten Days of Repentance"),
    (92, "פרשת וזאת הברכה", "Ve-zot ha-Berakhah",
     "Benjamin as Malkhut; an entry on Karo's promised martyrdom and on the Beit Yosef; the secret of the death and "
     "burial of Moses"),
    (93, "שיר השירים", "Song of Songs",
     "\"Love is strong as death\" (Song 8:6); the blessing of the moon; a note on Recanati"),
    (94, "מגילת רות", "Ruth and 2 Samuel",
     "Questions on Ruth 4:11–12; 2 Samuel 10:12, \"our people and the cities of our God\"; a rebuke about wine"),
    (95, "ישעיה סימן כו", "Isaiah",
     "Entries on Isaiah 26, 40, 42, 52, 55 and 66: who created these; repentance (with Hosea 14:2–4); the three "
     "grades of those who love Jerusalem; rebukes for wine, for joking and for reading the portion in haste"),
    (100, "עמוס", "Amos and Psalms",
     "Amos 5:2 on raising the Shekhinah; why Karo has not yet gone up to the Land of Israel; Psalm 19 read in full; "
     "Psalms 31, 34, 92, 112 and 122"),
    (102, "משלי סימן ג", "Proverbs",
     "\"In all your ways know Him\" (Proverbs 3:6); three kinds of fear; the pregnancy of Karo's wife; eating as an "
     "offering; the evil eye; rules for cutting the nails; a rebuke for an interruption in prayer"),
    (104, "איוב סימן לב", "Job",
     "Job 33:29: the three transmigrations of a man. The end of the book"),
]
have = {r["heading"] for r in t}
for page, heading, title, sub in new:
    if heading not in have:
        t.append({"page": page, "heading": heading, "title": title, "subtitle": sub})
p.write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(len(t), "rows")
