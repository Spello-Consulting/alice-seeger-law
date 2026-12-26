# Alice Seeger law site

- `site/build.py`: all page text and templates. `site/art.py`: illustrations. `site/assets/`: styles, script and fonts.
- `REVIEW-FOR-ALICE.md`: factual changes for Alice to check before launch.
- `source-site/`: a copy of the old site, for reference.

Build with `python3 site/build.py` (no dependencies). Output goes to `site/dist/`; publish it by committing those files to the root of the `gh-pages` branch.

At launch, set `PREVIEW = False` in `site/build.py` so search engines can index the site.
