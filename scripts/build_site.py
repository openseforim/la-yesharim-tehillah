"""Build the La-Yesharim Tehillah reader: docs/part-NN.html, docs/index.html, docs/work.json.

Usage: py -3.13 -I scripts/build_site.py              the whole reader
       py -3.13 -I scripts/build_site.py --show NN    print the Hebrew of part NN as the build sees it
       py -3.13 -I scripts/build_site.py --check NN   check part NN (counts, note calls, ⚠ marks); writes no file
The builder is in the build kit (openseforim/kit, module oskit.play: its first lines describe the files in data/
and the settings). The settings of this reader are in scripts/config.py.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import play  # noqa: E402

FRONT = ["The title page", "The dedication", "The author's guide", "The parable in prose", "The speakers"]


class Builder(play.Builder):
    def block_label(self, h, kind, page):
        if h["act"] == 0:
            return f"{FRONT[h['scene']]} (p. {page})"
        return super().block_label(h, kind, page)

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
