# The home page's 3D drawing

The drawing behind the home page (`../index.html`) with a live 3D drawing: the chip (the part) hovers, the cable to someone else's server slides away, and the chip drops into the board marked YOUR PROGRAM as the visitor scrolls. It follows [site-redesign.md](../../site-redesign.md) ("A part.", the datasheet look, its draft words and corrected facts). Made 2026-12-08. **It became the live home page on 2026-12-08, as an experiment for the owner to critique.** The page before it is in git history (`git show 8e3bc63:website/index.html`).

To look at it (the scene is a script module, so it needs a web server, not a double click):

    cd website && uv run --no-project python -m http.server 4188 --bind 127.0.0.1
    open http://127.0.0.1:4188/

- `../index.html`: the page. Its Markdown form `../index.md` was rebuilt from its words. Every word is ordinary HTML and the page is complete with scripts off; the drawing is decoration.
- `scene.js`: the drawing. `SHOTS` at the top holds the camera position for each section of the page.
- `three.module.min.js`: three.js 0.160.1 (MIT, `three.LICENSE`), served from this site so nothing comes from anyone else's server.
- The recorded answers on the first screen are real output of version 0.4.1: `uv run --no-project --with released/python/decisiongator-0.4.1-<platform>.whl code/record_answers.py`.
- The small panel at the bottom right (headline, drawing style, colours) is for choosing by eye. Remove it before shipping.

Checked in Chrome at 1440 x 900 and 390 x 844, light and dark, with less motion asked for, and with scripts off: 60 frames a second, no errors, 0.97 MB uncompressed (the library is 671 KB of it, 166 KB once the server compresses).

Still left out of the page: the language tabs, the comparison table, "What if it gives a wrong answer?", the lazy loading of the live demo and its service worker (the blocker in the brief), the counted steps, and the Markdown and structured-data forms of the new words. What was learned about building such a page is kept in VidFact (`specs/websites.md`).
