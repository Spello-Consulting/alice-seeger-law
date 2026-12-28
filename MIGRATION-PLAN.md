# Migration and launch plan

For Nick. This repository is public, so don't write passwords, FTP account names or personal details in this file.

| When | Step |
|---|---|
| **Now, without Alice** | 0 prepare, 1 create Alice's GitHub account, 2 move the repository |
| **With Alice, in person** | 3 hand over GitHub and set up Claude, 4 go live |

Going live doesn't depend on steps 1 to 3, so it can happen earlier if time runs short.

## Decide first

**1. Which GitHub plan?** GitHub Team is a plan for *organizations*, billed per person ($4 a month each). If the repository goes in Alice's own account, as planned, the choice is Free or Pro.

| Option | Good for | Catch |
|---|---|---|
| **Personal account, Free (recommended to start)** | Everything we use now works on Free while the repository is public | Drafts, notes and history are public |
| Personal account, Pro | Allows a private repository that still has a preview | Paid; the preview itself can still be opened by anyone with the link |
| Organization on Team | Several people managing many repositories | Alice still needs a personal login as well, and Nick uses a second paid seat if the repository is private |

Upgrading from Free to Pro later doesn't change any addresses. Don't make the repository private while on Free: the preview would stop working.

**2. Who pays** for Claude Pro? Use Alice's own card and email, so that nothing depends on Nick. GitHub Free needs no card.

**3. Which review answers must come before launch?** See step 4.

## 0. Prepare (now)

- [x] Merge this plan, `CLAUDE.md`, `style-guide.md` and `.claude/skills/` into `main`. Alice's Claude only sees what is on `main`.
- [ ] Get Alice's OK to create a GitHub account on Alice's behalf, and agree the username.
- [ ] Ask Alice to answer the review list, starting with the rows in step 4.
- [ ] Confirm that you can sign in to InMotion cPanel.
- [ ] Merge or close any unfinished work on other branches.
- [ ] Ask Alice to have the Windows computer, Android phone, email access and a payment card ready for the visit.

## 1. Create Alice's GitHub account (now)

This is Alice's account from the start. Use it only for setup, and do your own work from your own account.

- [ ] Sign up at https://github.com/signup on the **Free** plan. Use a spare email address that isn't on another GitHub account, or Alice's own if Alice can send you the emailed code.
- [ ] The username becomes part of the preview address: `alice-seeger`, if available, gives `https://alice-seeger.github.io/alice-seeger-law/`. Changing it later changes that address.
- [ ] Verify the email address. The transfer needs it.
- [ ] Turn on two-factor sign-in and keep the recovery codes safe until the handover.

Don't create Alice's Claude account this way. Changing the email on a Claude account may not be possible, so Alice signs up in person in step 3.

## 2. Move the repository (now)

Moves with it: all files, history and branches, and the saved FTP secrets. **Doesn't** move: the preview address. The old preview link stops working and isn't redirected.

- [ ] Nick: in the repository, **Settings > General > Danger Zone > Transfer ownership**, and enter Alice's username. Keep the name `alice-seeger-law`.
  - GitHub's instructions only cover moving from an organization to *your own* account. If it won't accept Alice's username, transfer it to your personal account first, then from there to Alice.
- [ ] As Alice: accept using the link in GitHub's email. It **expires after one day**.
- [ ] As Alice: **Settings > Collaborators**. If your own account isn't listed, add it, then accept the invitation from your account.
- [ ] As Alice: install the **Claude GitHub App** from https://github.com/apps/claude, for `alice-seeger-law` only. Your Claude sessions may need it to update the repository, and Alice's project will.
- [ ] Never create another repository called `alice-seeger-law` where the old one was. That permanently breaks the redirect from the old address.

**Check that it still works**
- [ ] **Settings > Secrets and variables > Actions** lists `FTP_SERVER`, `FTP_USERNAME` and `FTP_PASSWORD`.
- [ ] **Settings > Pages** shows "Deploy from a branch", `gh-pages`, `/ (root)`. Set it if not.
- [ ] **Actions** tab: enable workflows if asked, open the latest "Update preview" run and choose **Re-run all jobs**. If the preview address doesn't open, save the Pages setting again.
- [ ] Open the new preview address.
- [ ] Start a new Claude session on the repository at its new address, from your own account. Ask it to publish, and check that https://www.aseegerlaw.com/new-site/ still works. This only updates the draft address. If Claude says there is nothing to publish, re-run the latest "Publish to InMotion" run from the Actions tab instead. If Claude isn't allowed to publish, run `site/release.sh publish` from an up-to-date copy on your own computer.

**What changes for Nick**
- As a collaborator you can still push changes and update secrets. Only Alice can change visibility, delete or transfer the repository.
- Start new Claude sessions from the repository at its new address. To update a copy on your computer, replace `ALICE-USERNAME` and run:

```bash
git remote set-url origin https://github.com/ALICE-USERNAME/alice-seeger-law.git
```

## 3. Hand over GitHub and set up Claude (with Alice)

Alice types all passwords and stores them in Alice's own password manager.

### Hand over the GitHub account

In GitHub's **Settings**, signed in as Alice:

- [ ] **Emails:** if Alice's own address isn't there yet, add it and verify it. Make it the primary address and remove yours.
- [ ] **Password and authentication:** Alice sets a new password.
- [ ] Set up two-factor sign-in on Alice's phone and remove your device.
- [ ] Generate **new recovery codes**, which cancels the old ones. Keep them somewhere other than the phone.
- [ ] **Sessions:** sign out every device that isn't Alice's.
- [ ] Check that Alice can sign out and back in without your help.

### Create the Claude account

- [ ] Sign up at https://claude.ai with an email address Alice will keep.
- [ ] Upgrade to **Pro**. It includes Claude Code and cloud sessions.

### Claude Code on Alice's computer and phone

Use **cloud** sessions, not local ones. The work then runs on Anthropic's computers, so the same conversations are on both devices and Alice's computer can be off. Unlike Lynn's setup, there should be no tools to install and no copy of the site on the computer.

**Connect GitHub (once, on the computer)**
- [ ] Alice signs in to https://claude.ai/code and connects Alice's GitHub account.
- [ ] If it asks, confirm that the Claude GitHub App is installed for `alice-seeger-law`. That was done in step 2.
- [ ] Keep the Default environment. No extra settings are needed.

**Windows**
- [ ] Install the Claude app from https://claude.com/download, sign in and open the **Code** tab.
- [ ] If it asks for Git for Windows, check first that **Cloud** is selected, not Local. Install Git only if it still insists.

**Create the project**
- [ ] In the Code tab, open **Projects > New project**. Name it "My website" and add `alice-seeger-law` under Context.
- [ ] In the project's settings (the gear), paste this under **General > Project instructions**:

> This project is Alice Seeger's law website. Alice is not technical: use plain, friendly language and never mention git, branches or pull requests. Follow the repository's CLAUDE.md and use its skills. Use one thread at a time, and start it without asking. Don't open pull requests; show changes with the preview skill. Publish only when Alice clearly asks to. Tell Alice the result in this conversation, with the preview link.

- [ ] Turn off scheduled tasks or extra threads it suggests, unless Alice wants them.

**Android**
- [ ] Install the Claude app from Google Play, sign in with the **same** Claude account, and open **Code**.
- [ ] Check that the "My website" project is there.

**Try it, with Alice doing the typing**
- [ ] "What can you do?" should give a short, plain list.
- [ ] On the computer, ask for a small wording change. Open the preview link.
- [ ] On the phone, continue the same conversation and ask to undo it. Check the preview again.
- [ ] Before launch, ask it to publish. It should say this goes to the draft address, and the change should appear at https://www.aseegerlaw.com/new-site/. Then say "undo that".
- [ ] Watch for Claude stopping to ask permission, or refusing to update the preview or publish. Sort that out now, while you're there.

**If the project feels complicated or slow**, use ordinary sessions instead: Code tab, choose Cloud and `alice-seeger-law`, and type. The repository's instructions and skills work the same way. A project also uses up a Pro plan's allowance faster, because its main conversation and each thread all count.

**Good to know:** a Claude project belongs to one person. Nick can't open Alice's, but can see every change on GitHub and work on the site from a separate account.

## 4. Go live

### What must be settled first

The full list is in [REVIEW-FOR-ALICE.md](REVIEW-FOR-ALICE.md). These rows shouldn't wait until after launch:

| Row | Why it matters at launch |
|---|---|
| 1 | The site gives the federal estate tax exemption for deaths in 2026. From January 1, 2027 that is last year's figure |
| 2 | The fees were carried over from a site last updated in 2013 |
| 3 | The legal disclaimer appears on every page and is new |
| 20 | It promises a written price before work begins |
| 21 to 25 | Area served, Oregon tax statements, contact details, and house calls |

- [ ] Alice has answered these rows and the changes are in the preview.
- [ ] Alice has looked through every page, on a computer and a phone.
- [ ] Alice has said, in so many words, that the site can go live.

### Back up the old site

This is the only way back: `site/release.sh undo` can't restore the old site, and going live overwrites its home page.

- [ ] In cPanel, open **Domains** and note the folder for `aseegerlaw.com`. This plan assumes it is `public_html`.
- [ ] In **File Manager**, turn on **Show Hidden Files**, compress that whole folder to a zip, and download it. Open the zip to check it.
- [ ] Look for `index.htm`, `index.php` or `.htaccess` in that folder. They can take priority over the new `index.html`. Ask Claude before changing one.

### Switch over

- [ ] In cPanel's **FTP Accounts**, create an account whose directory is exactly `public_html`. cPanel suggests a subfolder such as `public_html/name`: delete the extra part. Don't alter any email or DNS settings.
- [ ] In GitHub, update the `FTP_USERNAME` and `FTP_PASSWORD` secrets to the new account. **Don't publish anything between this step and the next.**
- [ ] Ask Claude: *"Set SITE_LIVE to 1 in publish.yml, send it to main, then publish."* This also lets search engines list the site.
- [ ] Wait until Claude confirms that the "Publish to InMotion" run succeeded.

### Check it in a browser, computer and phone

- [ ] https://www.aseegerlaw.com/ and https://aseegerlaw.com/ both show the new site with a padlock.
- [ ] Every menu link works, and so do the phone and email links.
- [ ] An old address, https://www.aseegerlaw.com/page8.html, goes to Pricing.
- [ ] On the home page, View Source has no `noindex`.
- [ ] Alice can still send **and** receive email.

### If it goes wrong

Extract the backup zip over `public_html` in File Manager. That brings back the old home page and pages. Then set `SITE_LIVE` back to `'0'`, point the FTP secrets back at the draft account, and work out what happened without any rush.

### Afterwards

- [ ] Have Alice make one real change and publish it.
- [ ] Delete the `new-site` folder and its FTP account. Review-list links to it will stop working.
- [ ] Don't publish from the old website builder again. It could overwrite the new site.
- [ ] Ask Claude to remove `REVIEW-FOR-ALICE.md` and this plan, and to update `CLAUDE.md` and `README.md` to match.
- [ ] Put a yearly reminder in Alice's calendar, each January: ask Claude "Is anything on my site out of date?"

## Where these facts come from

Checked December 28, 2026: GitHub on [transferring a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository), [plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), [pricing](https://github.com/pricing), [secrets](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets) and [collaborators](https://docs.github.com/en/account-and-profile/reference/permission-levels-for-a-personal-account-repository); Claude Code on [cloud sessions](https://code.claude.com/docs/en/claude-code-on-the-web), [the desktop app](https://code.claude.com/docs/en/desktop-quickstart), [mobile](https://code.claude.com/docs/en/mobile) and [projects](https://code.claude.com/docs/en/claude-projects). The cPanel steps haven't been checked against Alice's account.
