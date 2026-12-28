---
name: edit-site
description: Change, add or remove anything on Alice's website, such as wording, fees, contact details, a section, a whole page, or colors and layout. Use whenever Alice asks for a change or sends new text for the site.
---

Follow `CLAUDE.md` and `style-guide.md`.

1. **Find it.** The text is in `site/build.py`. The same fact often appears in several places (fees are on Pricing, Why plan and Small business; phone and email are in the footer, on Contact and in the call-to-action). Search for all of them, including page descriptions and the hidden search-engine block on the home page.
2. **Ask only if you must.** If the request could mean two things, ask one question with a suggested answer. Otherwise go ahead.
3. **Make the change asked for, and no more.** Use Alice's wording exactly when Alice gives it. If you draft wording, say so, so that Alice knows to check it. If you notice something else, mention it afterwards instead of changing it.
   - A new page needs its own function in `site/build.py`, a call in the list at the bottom, and usually a link in `NAV` or the footer.
   - When a page is renamed or removed, fix the links to it and the `OLD` list of old addresses.
   - For a legal figure or rule, check the official source and tell Alice what it says. Alice decides.
4. **Check it.** Run `python3 site/build.py`, open the changed pages from `site/dist/` in the browser at phone and desktop width, and look at them.
5. **Show it.** Commit, then use the `preview` skill. Tell Alice in a sentence or two what changed and where to look, then ask whether to publish or change anything else.

If Alice sends answers to `REVIEW-FOR-ALICE.md` ("1 to 6 OK, 7: change to..."), read back the ones that need a change, make them together and show one preview. Don't treat a row without an answer as approved.
