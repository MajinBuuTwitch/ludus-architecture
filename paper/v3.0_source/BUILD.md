# The Ludus Architecture, version 3.0

This source distribution accompanies the v3.0 edition dated 6 December 2026. The standalone manuscript text is The_Ludus_Architecture_v3.0.md. The rendered manuscript adds the edition cover to the canonical 83-page version 2.0 and appends 14 pages of new material. Its PDF contains section bookmarks and separate page labels for each part.

## Build the supplied edition

With Python and pypdf available, run `python assemble.py` in a newly extracted copy of the source directory. The script reads the three supplied print components, creates The_Ludus_Architecture_v3.0.pdf and compares the streams of each of the original 83 pages to the newly assembled edition. The script refuses to replace an existing output. PDF metadata and serialization can vary with tool versions.

## Edit the text

The full Markdown includes the original v2 text and its figure, with the new abstract, edition guide and Part IV. The exact print components front.html and part-iv.html define the layout of the new material. After editorial changes, keep the corresponding HTML, Markdown and edition metadata in agreement. To reprint edited HTML with Playwright and a locally available Chromium browser, copy the two HTML files and print.cjs to an empty directory, set CHROME_PATH to the installed browser if necessary, and run `node print.cjs`. Assemble the resulting PDFs with the canonical-v2.pdf component. The script’s length and bookmark checks are specific to this edition and need to be updated if pagination changes.

PUBLIC_EXCERPTS.md contains the three operator-approved excerpts, also printed on the last page. The separate review evidence archive and operator handoff are held privately. The paper describes evidence availability in Part IV.8.
