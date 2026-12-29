"""Build the La-Yesharim Tehillah reader: docs/part-NN.html, docs/index.html, docs/work.json.

Usage: py -3.13 -I scripts/build_site.py              the whole reader
       py -3.13 -I scripts/build_site.py --show NN    print the Hebrew of part NN as the build sees it
       py -3.13 -I scripts/build_site.py --check NN   check part NN (counts, note calls, ⚠ marks); writes no file
The builder is in the build kit (openseforim/kit, module oskit.play: its first lines describe the files in data/
and the settings). The settings of this reader are in scripts/config.py.
"""
import csv
import html
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import oslib, play  # noqa: E402

FRONT = ["The title page", "The dedication", "The author's guide", "The parable in prose", "The speakers"]


class Builder(play.Builder):
    def block_label(self, h, kind, page):
        if h["act"] == 0:
            return f"{FRONT[h['scene']]} (p. {page})"
        return super().block_label(h, kind, page)

    def index_page(self):
        super().index_page()
        self.corrections_page()

    def corrections_page(self):
        """docs/corrections.html and docs/corrections.tsv: the press's list of the places that it corrected in the print."""
        src = self.root / "source" / "La-Yesharim-Tehillah-corrections.tsv"
        with src.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f, delimiter="\t"))[1:]
        x = lambda s: html.escape(s, quote=False)  # noqa: E731
        body = []
        for k, (p, line, word, old, new, kind, reason, sure) in enumerate(rows, 1):
            body.append(f'<tr id="k{k}"><td><a href="{C.SCAN.format(p)}">{p}</a></td><td>{line}</td><td>{word}</td>'
                        f'<td lang="he" dir="rtl">{x(old)}</td><td lang="he" dir="rtl">{x(new)}</td>'
                        f'<td>{x(kind)}</td><td>{x(reason)}</td><td>{x(sure)}</td></tr>')
        page = oslib.HEAD_LINES.format(title=f"Corrections of the 1743 print — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Corrections</span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>Corrections: Baal Shem Tov House Press</h1>
<p class="sub">The {len(rows)} places where the Hebrew text differs from the first print, Amsterdam 1743</p>
</header>
<article class="bgnote">
<p>This list is the work of <a href="{C.PRESS}">Baal Shem Tov House Press</a>, whose Hebrew text this reader uses, and is published here with its permission
(<a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>). "Page" is the page of the scan, and opens it; "line" and "word" count
from the top of the page. The same list as a table: <a href="corrections.tsv" download>corrections.tsv</a>.</p>
<div class="tablewrap"><table>
<thead><tr><th>Page</th><th>Line</th><th>Word</th><th>The print</th><th>Our text</th><th>Kind</th><th>Reason</th><th>How sure</th></tr></thead>
<tbody>
{chr(10).join(body)}
</tbody></table></div>
</article>
<footer><nav class="crumb foot" aria-label="Parts"><span><a href="index.html">All parts</a></span></nav></footer>
</body>
</html>
"""
        (self.docs / "corrections.html").write_text(page, encoding="utf-8")
        shutil.copyfile(src, self.docs / "corrections.tsv")
        print(f"wrote docs/corrections.html: {len(rows)} corrections")

    def part_page(self, num, *args, **kw):
        """Part 1, the front matter, is our own transcription: another source link and another "About this text"."""
        if num != 1:
            return super().part_page(num, *args, **kw)
        keep = C.SRC_LINK, C.PART_ABOUT
        C.SRC_LINK, C.PART_ABOUT = C.FRONT_LINK, C.FRONT_ABOUT
        try:
            return super().part_page(num, *args, **kw)
        finally:
            C.SRC_LINK, C.PART_ABOUT = keep


B = Builder(ROOT, C)
hebrew_blocks = B.hebrew_blocks

if __name__ == "__main__":
    B.run()
