---
name: publish
description: Put the previewed changes on Alice's public website. Use only when Alice clearly asks to publish or go live, never on your own initiative.
---

1. **See what will go out.** Publishing sends everything in the preview, not just the latest change:
   ```bash
   git fetch -q origin +main:refs/remotes/origin/main +live:refs/remotes/origin/live
   git diff origin/live origin/main -- site ':!site/upload.py' ':!site/*.sh'
   ```
   If your latest change isn't on `main`, use the `preview` skill first.
2. **Tell Alice** in plain words what will change. If that is only what Alice has just seen and asked to publish, go straight on. If it includes anything else, such as an older change or one from Nick, or if Alice hasn't been shown the preview, ask first.
3. **Publish:** `site/release.sh publish`. If it says there is nothing to do, tell Alice the site is already up to date.
4. **Confirm it.** Find the "Publish to InMotion" run for the new commit on `live` and wait for it to finish:
   ```bash
   gh api 'repos/{owner}/{repo}/actions/runs?branch=live&per_page=3' --jq '.workflow_runs[] | [.name, .head_sha[0:7], .status, .conclusion] | @tsv'
   ```
   Never say it is published before that run has succeeded.
5. **Tell Alice** it's done, with the address, and ask Alice to take a look. You can't open the site yourself because the host blocks automated visits. Mention that "undo that" puts the previous version back.

Check `SITE_LIVE` in `.github/workflows/publish.yml` for the address: `'1'` is https://www.aseegerlaw.com/, and `'0'` is the draft at https://www.aseegerlaw.com/new-site/. Changing that setting is the launch itself. It is in `MIGRATION-PLAN.md` and is done with Nick.

If the run fails, the site may be partly updated. Read the log, and try once more if it was a connection problem. Otherwise tell Alice that the update didn't finish and Nick needs to help.
