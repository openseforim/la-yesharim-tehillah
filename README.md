# Moses Ḥayyim Luzzatto, *La-Yesharim Tehillah*: Hebrew and English

*Praise Befits the Upright* (Amsterdam 1743): an allegorical play in three acts of Hebrew verse, by the author of *Mesillat Yesharim*, for the wedding of
Jacob de Chaves and Rachel da Veiga Henriques. Hebrew text with an English translation line by line.

**Read it:** <https://openseforim.org/la-yesharim-tehillah/>

## Status

Complete: the front matter, 3 acts, 15 scenes, 1,392 lines of verse. The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand. A second agent
compared each part with the Hebrew.

## The Hebrew text

**Hebrew text: [Baal Shem Tov House Press](https://baalshemtovhouse.com/manuscripts/la-yesharim-tehillah)** (December 2026, CC BY-SA 4.0), used with permission. It follows the first print
([HebrewBooks 43065](https://hebrewbooks.org/43065)). It was read with the help of AI tools and tested. The press corrected 877 places of the print. Its list, with the
reasons, is published here with its permission: `source/La-Yesharim-Tehillah-corrections.tsv`, and as [a page of the reader](https://openseforim.org/la-yesharim-tehillah/corrections.html).
The reader has a note for each corrected letter and speaker's name.
The front matter (PDF pages 2–9) is our own transcription: `source/front-matter-1743.txt`.

## Corrections

A mistake in the text or the translation: [open an issue](https://github.com/openseforim/la-yesharim-tehillah/issues). A mistake in the Hebrew of the play also goes to the press.

## Licence

Text and translation: CC BY-SA 4.0. Please keep the credit line of the Hebrew text.

## For developers

| File | Use |
|---|---|
| `scripts/extract_hebrew.py` | the sources in `source/` → `data/he_all.json` and the notes on corrected letters |
| `scripts/config.py`, `scripts/build_site.py` | settings, build (`oskit.play` of the [build kit](https://github.com/openseforim/kit)); `--show NN`, `--check NN` |
| `docs/scans/` | page images, made with `py -3.13 -m oskit.scans <PDF> docs/scans --pages 2-81 --name "p{page:02}.jpg"` |
| `scripts/verses.py`, `scripts/serve_preview.py` | Bible references; local preview |

The pages are built and published by GitHub Actions; `docs/*.html` and `docs/work.json` are not committed. The survey of the sources is in `RESEARCH.md`.
