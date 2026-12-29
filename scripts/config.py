"""Settings of the La-Yesharim Tehillah reader, used by build_site.py."""

SLUG = "la-yesharim-tehillah"
TITLE_HE = "לישרים תהלה"
PRESS = "https://baalshemtovhouse.com/manuscripts/la-yesharim-tehillah"
SRC_LINK = (PRESS, "Hebrew text: Baal Shem Tov House Press")
BY_ID, BY_ANCHORS = None, {}    # not from Project Ben-Yehuda
FIRST_PAGE, LAST_PAGE = 2, 81   # pages of the PDF, HebrewBooks 43065 (the print has no page numbers that we use)
SCAN = "https://hebrewbooks.org/pdfpager.aspx?req=43065&pgnum={}"
SCAN_TITLE = "page {page} of the scan of the 1743 print: show the scan"
PDF_OFFSET = 0
SKIP_EMPTY = True               # no heading for notes in a part that has none

# number: (title, subtitle, first (act, scene), last (act, scene)). Act 0 is the front matter: 0 the title page, 1 the
# dedication, 2 the author's guide to the scenes, 3 the parable in prose, 4 the speakers. The author's word for an act is
# ḥelek ("part"), for a scene dibbur ("speech"); the reader says Act and Scene, as the two other plays do.
PARTS = {
    1: ("The dedication, the author's guide, the story of the parable, the speakers",
        "Ramḥal's dedication of the play to Jacob de Chaves and Rachel da Veiga Henriques; what each scene hints at; the plot "
        "in prose; the list of the speakers",
        (0, 0), (0, 4)),
    2: ("Act 1, scenes 1–3", "The Parable speaks to the couple; Praise alone among the mountains; Pride and Deceit",
        (1, 1), (1, 3)),
    3: ("Act 1, scenes 4–5",
        "Reason, Uprightness and Patience: the shepherd's life and the courts of kings; Folly laughs at the scholars",
        (1, 4), (1, 5)),
    4: ("Act 2, scene 1", "Reason comforts Uprightness: the storm that passes, and the errors of the eye", (2, 0), (2, 1)),
    5: ("Act 2, scene 2", "Uprightness finds Inquiry on the mountain, and hears of the wonders of plants", (2, 2), (2, 2)),
    6: ("Act 2, scenes 3–4", "The prayer of Praise, and her flight from Uprightness; Folly brings news; the echo answers",
        (2, 3), (2, 4)),
    7: ("Act 3, scene 1", "The feast, the storm, and the elder's memory of the two boys", (3, 0), (3, 1)),
    8: ("Act 3, scenes 2–3", "Folly looks for Reason; the book of signs is read before Judgment", (3, 2), (3, 3)),
    9: ("Act 3, scene 4", "The regret of the Multitude, and the promise of Reason", (3, 4), (3, 4)),
    10: ("Act 3, scenes 5–6", "Uprightness is recognized; the wedding, and the song of the singers", (3, 5), (3, 6)),
}
PLAN = ""
PAGES = {}      # the page starts are in data/he_all.json
FIXES = []

ABOUT = """Moses Ḥayyim Luzzatto (Ramḥal; Padua 1707 – Acre 1746), the author of <i>Mesillat Yesharim</i>, wrote
<i>La-Yesharim Tehillah</i> ("Praise Befits the Upright", after Psalm 33:1) in Amsterdam, for the wedding of Jacob de Chaves
and Rachel da Veiga Henriques, and it was printed there in the Hebrew year 5503 (1742/43). It is an allegory in three acts
of Hebrew verse. Praise, the daughter of the Multitude, was promised to the son of Truth. Through Deceit, Pride is taken for
that son, while the true one, Uprightness, lives among the people and is not recognized. A storm at the wedding feast, an old
man's memory and the court of King Judgment bring the truth to light."""

INDEX_BODY = f"""<h2>The Hebrew text</h2>
<ul>
<li><b>Hebrew text: <a href="{PRESS}">Baal Shem Tov House Press</a></b> (the edition of December 2026, CC BY-SA 4.0),
used with the kind permission of the press. It follows the first print, Amsterdam 1743, with its vowel points. The press made it
with the help of AI tools and tested it.</li>
<li><b>Corrections.</b> The press corrected 877 places of the print; 719 of them are missing or misplaced dots. The whole list, with
the reasons, is here: <a href="corrections.html">Corrections: Baal Shem Tov House Press</a>. A small number in our text is the call
of a note on a corrected letter or a corrected name of a speaker (46 places).</li>
<li><b>The front matter</b> (part 1: title page, dedication, the author's guide, the parable in prose, the speakers) is not in the
text of the press. We transcribed it from the scan. The print has no vowels there.</li>
<li><b>Scan:</b> the print of the press of the orphans of Solomon Proops, <a href="https://hebrewbooks.org/43065">HebrewBooks 43065</a>.
Page numbers are those of the PDF.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> One row is one line of verse; a line that two speakers share has a row for each. The names of the speakers, the
headings and the stage directions have rows of their own.</li>
<li><b>Acts and scenes.</b> The headings of the print name the persons of a scene but give no number. The numbers are the author's own,
from his guide in part 1. His words are <i>ḥelek</i> ("part") and <i>dibbur</i> ("speech").</li>
<li><b>The names</b> of the speakers are translated, because the play is built on them; the list of the speakers in part 1 gives the
Hebrew names.</li>
<li><b>English.</b> Close to the Hebrew, line for line; the meter and the rhymes at the ends of the scenes are not kept.</li>
<li><b>Biblical phrases.</b> The verse is built from phrases of the Bible. References in gray brackets identify them;
each was checked against the Hebrew text of the verse. Verse numbers are those of the Hebrew Bible.</li>
<li><b>Uncertain renderings</b> and word plays have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>"""

WORK = {"schema": 1, "slug": SLUG, "order": 28, "kind": "translation",
        "title": "Moses Ḥayyim Luzzatto, *La-Yesharim Tehillah*", "short_title": "*La-Yesharim Tehillah*",
        "title_he": TITLE_HE, "author": "Moses Ḥayyim Luzzatto (Ramḥal, 1707–1746)", "source_lang": "Hebrew",
        "status_label": "Complete · 3 acts, 15 scenes, 1,392 lines of verse",
        "start": "part-01.html", "start_label": "Dedication and plot",
        "summary": "Ramḥal's allegorical wedding play of 1743, on Praise, Uprightness and Pride: Hebrew verse with an "
                   "English translation line by line.",
        "base_edition": {"label": "Amsterdam 1743; Hebrew text: Baal Shem Tov House Press (2026)",
                         "scan_url": "https://hebrewbooks.org/43065"},
        "method": "Line-aligned Hebrew and English; the Hebrew text of Baal Shem Tov House Press (CC BY-SA 4.0), with our own "
                  "transcription of the front matter from the scan.",
        "cite": "Moses Ḥayyim Luzzatto, *La-Yesharim Tehillah*, Hebrew text (Baal Shem Tov House Press) with English "
                "translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/la-yesharim-tehillah/",
        "repo": "https://github.com/openseforim/la-yesharim-tehillah",
        "doi": "10.5281/zenodo.25716060",
        "text_credit": {"label": "Hebrew text: Baal Shem Tov House Press", "url": PRESS, "not_for": ["part-01.html"]},
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}

# --- the names and lines of the pages (read by the build kit's play builder, oskit.play) ---
SHORT = "Luzzatto, La-Yesharim Tehillah"
TITLE_HTML = "Moses Ḥayyim Luzzatto, <i>La-Yesharim Tehillah</i>"
SUBTITLE = "Praise Befits the Upright: an allegorical Hebrew play in verse, with an English translation line by line"
BACKGROUND_BLURB = "Ramḥal and his last play: the author, the wedding, the allegory, the plot and the print"
ED_NOTE = "note {n} on the print"
ED_HEAD = "Corrected letters of the 1743 print"
# "About this text" of a part page; {n} is the number of verse lines
PART_ABOUT = f"""{{n}} lines of verse. Hebrew text: <a href="{PRESS}">Baal Shem Tov House Press</a> (CC BY-SA 4.0), after the first
print, Amsterdam 1743. One row is one line of verse; the names of the speakers and the stage directions have rows of their own.
References in <span class="ref">[gray brackets]</span> are the translator's identifications of biblical and rabbinic phrases, each
checked against the source. <a class="warn" href="#notes">⚠</a> marks an uncertain rendering or a word play. A small number is the
call of a note on a corrected letter of the print. "p. 14" is the start of a page of the scan."""
# the same two for part 1, the front matter
FRONT_LINK = ("https://hebrewbooks.org/43065", "Transcribed from the first print, Amsterdam 1743")
FRONT_ABOUT = """The front matter of the first print, Amsterdam 1743, in prose, transcribed from the scan for this reader; the print has no
vowels here. One row is a sentence or two. References in <span class="ref">[gray brackets]</span> are the translator's
identifications of biblical and rabbinic phrases, each checked against the source. <a class="warn" href="#notes">⚠</a> marks a word play
or an uncertain reading. "p. 3" is the start of a page of the scan."""
