"""Make data/he_all.json, the blocks of the Hebrew for the build kit's play builder, and the notes on the corrected
letters of the print (data/ed_notes.he.json, data/ed_notes.en.json).   py -3.13 -I scripts/extract_hebrew.py

Sources: source/front-matter-1743.txt (our transcription of PDF pages 2-9) and the two files of Baal Shem Tov House
Press: source/La-Yesharim-Tehillah-text.txt (its key is at the top of the file) and ...-corrections.tsv.

Act 0 is the front matter (scene 0 the title page, 1 the dedication, 2 the author's guide to the scenes, 3 the parable in
prose, 4 the speakers). Acts and scenes have the author's own numbers from his guide (p. 6-7): the speech of the Parable is
Act 1, scene 1, and the second printed heading of Act 1, scene 5 ("ילך המון ...") is a stage direction in that scene.
"pages": [line index in the block, page of the PDF]. The press's marks > (an indented line) and + (a line shared by two
speakers) are kept in "indent" and "shared"; the reader does not show them.
A note is made for each corrected letter, name and speaker (kinds "letter" and "name"; 46 notes), not for vowels and dots."""
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "source"
nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731
blocks, act, scene, page, printed = [], 0, -1, None, 0
where = []      # (page, printed line, block, line index) of each verse line


def add(kind, text):
    global page
    b = blocks[-1] if blocks else None
    if not (b and b["kind"] == kind and kind in ("verse", "scene", "prose", "cast") and (b["act"], b["scene"]) == (act, scene)):
        b = {"kind": kind, "act": act, "scene": scene, "lines": [], "calls": [], "pages": [], "indent": [], "shared": []}
        blocks.append(b)
    i = len(b["lines"])
    if kind == "verse":
        if text.startswith(">"):
            b["indent"].append(i)
            text = text[1:]
        if "+" in text:
            b["shared"].append(i)
            text = text.strip("+")
    if page:
        b["pages"].append([i, page])
        page = None
    b["lines"].append(text.strip())
    return b, i


for t in (SRC / "front-matter-1743.txt").read_text(encoding="utf-8").splitlines():
    tag, _, rest = t.partition(" ")
    if tag == "@PAGE":
        page = int(rest)
    elif tag == "@SCENE":
        scene += 1
        add("scene", rest)
    elif tag in ("@PROSE", "@CAST", "@SUB"):
        add({"@PROSE": "prose", "@CAST": "cast", "@SUB": "subhead"}[tag], rest)

lines = (SRC / "La-Yesharim-Tehillah-text.txt").read_text(encoding="utf-8-sig").splitlines()
lines = lines[next(i for i, t in enumerate(lines) if t.startswith("@PAGE 10")):]
act, scene, prev, now = 1, 0, "", 0
for t in lines:
    if not t.strip():
        continue
    tag, _, rest = t.partition(" ")
    if tag == "@PAGE":
        page = now = int(rest)
        continue
    elif tag == "@SCENE":
        if rest.startswith("חלק "):
            act, scene = {"שני": 2, "שלישי": 3}[rest.split()[1]], 0
            add("act", rest)
        elif rest.startswith("ילך המון"):
            add("stage", rest)
        else:
            if prev != "@SCENE" or scene == 0:
                scene += 1
            add("scene", rest)
    elif tag == "@NAME":
        add("speaker", rest)
    elif tag == "@DIR":
        add("stage", rest)
    elif tag == "@ECHO":
        add("speaker", "[קול]")     # the print gives the echo no name; the press calls it Kol
        where.append((now, *add("verse", rest)))
    else:
        if prev == "@ECHO":
            add("speaker", "[תהלה]")    # she speaks again; no name in the print, so in brackets
        where.append((now, *add("verse", t)))
    prev = tag

# --- the corrected letters of the print -------------------------------------------------------------------------
he, en, n = {}, {}, 0
points = re.compile("[\u0591-\u05C7]")
with (SRC / "La-Yesharim-Tehillah-corrections.tsv").open(encoding="utf-8-sig", newline="") as f:
    rows = [r for r in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)][1:]
found = []
for p, line, word, old, new, kind, reason, sure in rows:
    if kind == "letter":
        hits = [(b, i) for q, b, i in where if q == int(p) and nfc(new) in [nfc(w.strip("·:()")) for w in b["lines"][i].split()]]
        if not hits:
            print(f"not in a verse line, no note: p. {p}, line {line}: {old} -> {new}")
            continue
        if len(hits) > 1:
            first = min(k for k, w in enumerate(where) if w[0] == int(p))
            order = [(w[1], w[2]) for w in where[first:]]
            hits.sort(key=lambda h: abs(next(k for k, o in enumerate(order) if o[0] is h[0] and o[1] == h[1]) + 1 - int(line)))
            print(f"more than one place: p. {p}, line {line}: {new}: taken: {hits[0][0]['lines'][hits[0][1]]}")
        found.append((*hits[0], old, new, sure))
    elif kind == "name":
        b = next(b for q, b, i in where if q == int(p) and (new.strip("[]") == "יושר" and "בָּרוּךְ תְּהִי" in b["lines"][0]
                                                          or new == "המון" and "הֶרֶף שְׁעֵה" in b["lines"][0]))
        found.append((b, 0, None if old == "-" else old, new, sure))
index = {id(b): k for k, b in enumerate(blocks)}
for b, i, old, new, sure in sorted(found, key=lambda x: (index[id(x[0])], x[1])):
    n += 1
    b["calls"].append([i, n])
    if old is None:
        he[n], en[n] = "בדפוס חסר שם המדבר", "The print has no name of a speaker here."
    elif new == "המון":
        he[n], en[n] = "בדפוס: יושר", "The print gives this speech to Uprightness (יושר). The sense, and the continuation, show that the Multitude speaks."
    else:
        he[n] = f"בדפוס: {old}"
        en[n] = f"The print has {old}; corrected to {new}{'' if sure == 'sure' else ' (probable, not certain)'}."
for name, d in (("he", he), ("en", en)):
    (ROOT / "data" / f"ed_notes.{name}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
(ROOT / "data" / "he_all.json").write_text(json.dumps(blocks, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(blocks), "blocks,", len(where), "verse lines,", n, "notes")
for b in blocks:
    if b["kind"] in ("act", "scene"):
        c = sum(len(x["lines"]) for x in blocks if x["kind"] in ("verse", "prose") and (x["act"], x["scene"]) == (b["act"], b["scene"]))
        print(b["act"], b["scene"], b["kind"], c, b["lines"])
