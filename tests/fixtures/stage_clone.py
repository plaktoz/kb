#!/usr/bin/env python3
"""Build a throwaway clone of the vault for one pipeline stage, from a fixture. The real vault is never written.

  stage_clone.py FIXTURE STAGE DEST

STAGE is scrape, ingest or newsletter. The newsletter stage needs the wiki, daily digests and activity log as they
were at the fixture's source commit, so those are taken from that commit (git archive), not from the working tree. The clone gets the repo's committed tree (git archive of HEAD), so the scripts and
skills are the committed ones, plus the fixture's inputs for that stage. The clone has no git remote, so it
cannot push. Standard library only.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
STAGES = {
    "scrape": [("raw/url", "raw/url")],                                      # the URL list to scrape
    "ingest": [("raw", "raw")],                                              # the scraped articles to ingest
    "newsletter": [],                                                        # wiki, digests and log come from the commit
}
COMMIT_PATHS = {"newsletter": ["wiki", "daily-update", "kbm.log.md"]}


def build(fixture, stage, dest):
    if stage not in STAGES:
        sys.exit(f"unknown stage {stage!r}; use one of {', '.join(STAGES)}")
    fixture, dest = Path(fixture).resolve(), Path(dest).resolve()
    if not (fixture / "manifest.json").is_file():
        sys.exit(f"not a fixture: {fixture}")
    if dest.exists() and any(dest.iterdir()):
        sys.exit(f"destination is not empty: {dest}")
    dest.mkdir(parents=True, exist_ok=True)
    # the committed code and skills, without the vault's data folders, which the stage must not see
    tar = subprocess.run(["git", "-C", str(REPO), "archive", "HEAD", ".claude", "data"],
                         capture_output=True, check=True).stdout
    subprocess.run(["tar", "-x", "-C", str(dest)], input=tar, check=True)
    subprocess.run(["git", "-C", str(dest), "init", "-q"], check=True)
    for d in ("raw/url", "raw/processed", "raw/archived", "wiki", "daily-update", "topics"):
        (dest / d).mkdir(parents=True, exist_ok=True)
    (dest / "kbm.log.md").write_text("# KBM Activity Log\n\n| Date | File | Activity |\n")
    if stage in COMMIT_PATHS:
        commit = json.loads((fixture / "manifest.json").read_text())["source_commit"]
        snap = subprocess.run(["git", "-C", str(REPO), "archive", commit, *COMMIT_PATHS[stage]],
                              capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(dest)], input=snap, check=True)
    for src, dst in STAGES[stage]:
        for f in (fixture / src).glob("*.md"):
            shutil.copy2(f, dest / dst / f.name)
    if stage == "ingest":
        for f in (fixture / "raw" / "processed").glob("*.md"):
            shutil.copy2(f, dest / "raw" / f.name)
    os.makedirs(dest / ".scratch", exist_ok=True)
    return {"dest": str(dest), "stage": stage, "source_commit": json.loads((fixture / "manifest.json").read_text())["source_commit"]}


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    print(json.dumps(build(*sys.argv[1:4]), indent=1))
