---
name: undo
description: Take back a change to Alice's website, whether it is only in the preview or already public. Use when Alice says "undo", "put it back" or "go back to how it was".
---

First work out where the change is. If it isn't clear which change Alice means, ask.

**Only in the preview:** reverse that change on its own with `git revert`, leaving later work alone, then use the `preview` skill.

**Already public:**
1. Run `site/release.sh undo`. It puts back the version before the last publish.
2. Confirm that the "Publish to InMotion" run succeeded, as in step 4 of the `publish` skill, then tell Alice.
3. The change is still in the preview, so the next publish would bring it back. Offer to take it out there too.

**Going back further:** running `undo` twice returns to where you started. Use `site/release.sh list`, tell Alice the dates and what each version was, and run `site/release.sh restore <commit>` with the one Alice picks.

None of this can bring back the old website from before the launch. That needs the backup described in `MIGRATION-PLAN.md`, and Nick.
