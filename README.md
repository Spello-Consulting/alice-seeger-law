# Alice Seeger law site

- `site/build.py`: all page text and templates. `site/art.py`: illustrations. `site/assets/`: styles, script and fonts.
- `REVIEW-FOR-ALICE.md`: factual changes for Alice to check before launch.
- `source-site/`: a copy of the old site, for reference.

Build with `python3 site/build.py` (no dependencies). Output goes to `site/dist/`.

- **Preview:** every push to `main` updates the GitHub Pages preview (`.github/workflows/preview.yml`).
- **Publish:** `site/release.sh publish` moves `main` to the `live` branch, which uploads it to InMotion (`.github/workflows/publish.yml`). `site/release.sh undo` goes back one version.
- **Secrets:** publishing needs `FTP_SERVER`, `FTP_USERNAME` and `FTP_PASSWORD` in the repository's Actions secrets. The FTP account's own folder decides where the site goes.

At launch, change `SITE_LIVE` and `SITE_URL` in `publish.yml`, and switch the FTP secrets to an account for `public_html`.
