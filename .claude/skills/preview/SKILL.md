---
name: preview
description: Show Alice the latest draft of the website, including changes that aren't published yet. Use after any change, or when Alice asks to see the site or the preview.
---

1. If there are new changes, commit them and run `site/preview.sh`. It can wait up to five minutes, so allow for that in the command's timeout. If there are none, run it anyway: it prints the address.
2. Give Alice the link, straight to the changed page if there is one (for example the address plus `pricing.html`). It works on a phone and a computer.
3. Say that this is a draft and the public website hasn't changed. If it looks the same as before, wait a minute and refresh the page.

The preview isn't listed by search engines, but anyone with the link can open it. Don't call it private.

If the script fails, look at the "Update preview" run on GitHub and fix the cause. If your work conflicts with something already on `main`, keep both sets of changes and never discard someone else's.
