# Alice Seeger law site

- `site/build.py`: all page text and templates. `site/art.py`: illustrations. `site/assets/`: styles, script and fonts.
- `REVIEW-FOR-ALICE.md`: factual changes for Alice to check before launch.
- `CLAUDE.md`, `style-guide.md`, `.claude/skills/`: instructions for the Claude assistant Alice uses.
- `MIGRATION-PLAN.md`: moving this to Alice's accounts and going live.
- `source-site/`: a copy of the old site, for reference.

Build with `python3 site/build.py` (no dependencies). Output goes to `site/dist/`.

- **Preview:** every push to `main` updates the GitHub Pages preview (`.github/workflows/preview.yml`). `site/preview.sh` sends committed work there and prints the address.
- **Publish:** `site/release.sh publish` moves `main` to the `live` branch, which uploads it to InMotion (`.github/workflows/publish.yml`). `site/release.sh undo` goes back one version.
- **Secrets:** publishing needs `FTP_SERVER`, `FTP_USERNAME` and `FTP_PASSWORD` in the repository's Actions secrets. The FTP account's own folder decides where the site goes.

To launch, follow step 4 of `MIGRATION-PLAN.md`.
