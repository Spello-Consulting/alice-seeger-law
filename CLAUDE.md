# Alice Seeger law site

Alice, an attorney, owns this site and is not technical. Use plain language, give one step at a time, and do the git work yourself.

- Page text and templates are in `site/build.py`; styles are in `site/assets/`. Check changes with `python3 site/build.py`, which writes to `site/dist/`.
- **Editing:** a change reaches the preview when it is merged to `main`. GitHub Pages serves the preview.
- **Publishing:** the public site changes only when the user asks to publish. Say what will change, then run `site/release.sh publish`.
- **Undoing:** run `site/release.sh undo`. `main` still has the undone change, so offer to fix it there, or the next publish brings it back.
- After a publish or undo, check that the "Publish to InMotion" run succeeded before saying the site is updated. The job reads the home page back to confirm it. InMotion blocks automated web requests (error 406), so ask the user to look at the page in a browser.
- Fees, legal statements and biographical facts are Alice's to decide. Never change them unasked.
- Alice's email runs on the same InMotion account. Never suggest changing the domain's DNS records or touching files outside the website folder.
- Passwords live in GitHub Actions secrets. Never ask for one in chat or commit one.
