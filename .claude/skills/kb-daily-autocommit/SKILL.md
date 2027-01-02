---
name: kb-daily-autocommit
description: Run the full daily pipeline on a fresh branch, commit pipeline outputs, and open a PR into main. Use when cowork or automation should run the daily kb update unattended.
---

Run the following steps in order. Stop only if a git operation fails — pipeline failures are non-fatal and should be noted in the final commit message.

## Step 1: Prepare branch

### Pre-flight: check for untracked files

Run:

```bash
git status --porcelain wiki/ daily-update/ topics/ weekly-update/ raw/processed/ raw/url/ data/blocked-domains.md kbm.log.md
```

Filter the output for lines beginning with `??`. If any exist, **stop immediately** and print:

```
Aborted: untracked files found in pipeline output paths. Resolve before running autocommit:
  <list each ?? file>
```

Do not proceed until the working tree is clean in those paths.

### Branch setup

```bash
START=$(git symbolic-ref --quiet --short HEAD || git rev-parse HEAD)
git fetch origin main
git checkout -b daily/$(date +%Y-%m-%d-%H%M) origin/main
```

Note the branch name and `START` for use in later steps. The branch starts from `origin/main` rather than a local `main` checkout, because git refuses to check out `main` when another worktree holds it (as in `/kb-issue-dispatch`).

## Step 2: Run the daily pipeline

Invoke the `/kb-daily` skill and execute it. On Sundays it also runs `/kb-compound` and `/kb-weekly-newsletter` as its Step 5.

Collect the end-of-run summary produced by that pipeline. You will need these counts:
- Number of wiki notes ingested (count today's rows with `python3 .claude/skills/kb-log-rebuild/scripts/kb_log.py rows --since YYYY-MM-DD --count`; do not write inline Python)
- Number of articles scraped
- Newsletter filename (if saved)
- On Sundays: number of topic files updated and the weekly newsletter filename (if saved)

## Step 3: Check for output

Run:

```bash
git status --porcelain wiki/ daily-update/ topics/ weekly-update/ raw/processed/ raw/url/ data/blocked-domains.md kbm.log.md
```

If the output is empty (nothing changed), do the following and then stop:
1. Return to where the run started: `git checkout <START>`
2. Delete the branch: `git branch -D <branch-name>`
3. Print: `No pipeline output — branch and commit skipped.`

## Step 4: Commit pipeline outputs

Stage only the pipeline output paths. `data/blocked-domains.md` is one of them: the scrape step rewrites its `auto` rows, and leaving it out strands the change in the working tree after every run.

```bash
git add wiki/ daily-update/ topics/ weekly-update/ raw/processed/ raw/url/ data/blocked-domains.md kbm.log.md
```

Build the commit message using the counts from Step 2 in this format:

```
daily run YYYY-MM-DD HH:MM — N notes ingested, M articles scraped, newsletter: <filename or none>
```

On Sundays, append the weekly results:

```
daily run YYYY-MM-DD HH:MM — N notes ingested, M articles scraped, newsletter: <filename or none>, T topics compounded, weekly: <filename or none>
```

Commit:

```bash
git commit -m "<commit message>"
```

## Step 5: Push and open PR

```bash
git push -u origin <branch-name>
```

Then open a GitHub PR using the `gh` CLI:

```bash
gh pr create \
  --title "<commit message>" \
  --body "$(cat <<'EOF'
## Daily KB Run — YYYY-MM-DD HH:MM

<paste pipeline summary from Step 2 here>

> Merge to publish today's notes to main.
EOF
)" \
  --base main
```

Print the PR URL once created.

## Scratch files

Put temporary files (commit messages, PR bodies, lists of URLs or links) under `.scratch/`, never `/tmp`. The headless policy refuses writes to `/tmp`, and `.scratch/` is git-ignored.
