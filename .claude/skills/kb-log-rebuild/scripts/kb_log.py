#!/usr/bin/env python3
"""Read, append to and reconcile kbm.log.md, so skills never parse the log by hand.

  kb_log.py append DATE FILE ACTIVITY       append one row
  kb_log.py append --rows ROWS.json         append a JSON list of {date?, file, activity} rows
                                            (date defaults to today; ROWS.json may be - for stdin)
  kb_log.py rows [--activity A[,B]] [--since D] [--until D]
                                            list matching rows as {date, file, activity, note, path},
                                            in log order, keeping only the latest row per wiki note
                                            (or per File cell, for rows that name no live note)
  kb_log.py rows ... --count                print {"total": N, "by_activity": {activity: N}} instead of the rows
  kb_log.py week [DATE]                     ISO week of DATE (default today): {year, week, monday, sunday}
  kb_log.py reconcile [--dry-run]           drop blank lines inside the table, append an ingest row for
                                            every wiki note no ingest or ingest-dupe row points to (dated by
                                            its date_consumed, else the commit that added it, else today),
                                            and report ingest rows whose note no longer exists

A row's activity is the first word of its Activity cell; any words after it are its note. A row's
path is the live wiki note (outside wiki/archived/) its File cell names: the cell's first word if
that is such a note's path, else the one live note with that basename, else null. append rejects
an activity not in ACTIVITIES and skips rows already in the log. Neither append nor reconcile
rewrites an existing row, so every command is safe to rerun.

Run from the vault root. Standard library only.
"""
import json
import logging
import os
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import NamedTuple

log = logging.getLogger("kb_log")
LOG = Path("kbm.log.md")
HEADER = "| Date | File | Activity |"
ACTIVITIES = (
    "ingest", "ingest-dupe", "scrape", "scrape-failed", "scrape-dupe", "news-fetch", "newsletter",
    "compound", "delete", "reorg", "research", "lessons", "canvas", "archive", "librarian",
)
INGESTS = ("ingest", "ingest-dupe")
DATE_CONSUMED_RE = re.compile(r"^date_consumed:\s*['\"]?(\d{4}-\d{2}-\d{2})", re.M)


class Row(NamedTuple):
    date: str
    file: str
    activity: str
    note: str


def parse_line(line):
    if not line.startswith("|"):
        return None
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) < 3 or cells[0] == "Date" or set(cells[0]) <= set("-: "):
        return None
    activity, _, note = cells[-1].partition(" ")
    return Row(cells[0], "|".join(cells[1:-1]).strip(), activity, note.strip())


def parse(text):
    return [row for line in text.splitlines() if (row := parse_line(line))]


class Wiki:
    def __init__(self, root):
        self.root = root
        self.live = sorted(p.relative_to(root).as_posix() for p in (root / "wiki").rglob("*.md")
                           if p.relative_to(root / "wiki").parts[0] != "archived")
        self.live_set = set(self.live)
        self.by_name = {}
        for path in self.live:
            self.by_name.setdefault(path.rsplit("/", 1)[-1], []).append(path)

    def resolve(self, file):
        token = file.split(" ", 1)[0]
        if token in self.live_set:
            return token
        name = token.rstrip("/").rsplit("/", 1)[-1]
        found = self.by_name.get(name if name.endswith(".md") else name + ".md", [])
        return found[0] if len(found) == 1 else None


def _iso(text, what):
    try:
        return date.fromisoformat(text).isoformat()
    except ValueError:
        sys.exit(f"{what} must be YYYY-MM-DD, got {text!r}")


def _cell(text):
    return re.sub(r"\s*[\r\n]+\s*", " ", str(text)).replace("|", "/").strip()


def _activities(names):
    bad = [a for a in names if a not in ACTIVITIES]
    if bad:
        sys.exit(f"unknown activity {', '.join(bad)}; valid: {', '.join(ACTIVITIES)}")
    return names


def render(rows):
    today = date.today().isoformat()
    _activities([r["activity"] for r in rows])
    return [f"| {_iso(r.get('date') or today, 'date')} | {_cell(r['file'])} | {r['activity']} |" for r in rows]


def insert_lines(text, new):
    lines = text.splitlines()
    table = [i for i, line in enumerate(lines) if line.startswith("|")]
    if not table:
        lines += ["", HEADER] if lines else [HEADER]
        table = [len(lines) - 1]
    at = table[-1] + 1
    return "\n".join(lines[:at] + new + lines[at:]) + "\n"


def append(root, rows):
    path = root / LOG
    text = path.read_text() if path.exists() else "# KBM Activity Log\n"
    existing = {line.strip() for line in text.splitlines()}
    new = [line for line in dict.fromkeys(render(rows)) if line not in existing]
    for line in new:
        log.debug("new row: %s", line)
    if new:
        path.write_text(insert_lines(text, new))
        log.info("appended %d row(s) to %s", len(new), LOG)
    else:
        log.info("nothing to append: all %d row(s) already in %s", len(rows), LOG)
    return {"appended": len(new), "skipped_existing": len(rows) - len(new)}


def rows(root, activities=None, since=None, until=None):
    wiki = Wiki(root)
    latest = {}
    scanned = kept = 0
    for row in parse((root / LOG).read_text(errors="replace")):
        scanned += 1
        if activities and row.activity not in activities:
            continue
        if (since or until) and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row.date):
            log.debug("skipped row without a valid date: %s | %s", row.date, row.file)
            continue
        if (since and row.date < since) or (until and row.date > until):
            continue
        kept += 1
        path = wiki.resolve(row.file)
        key = path or row.file
        latest.pop(key, None)
        latest[key] = {**row._asdict(), "path": path}
        if not path:
            log.debug("row names no live wiki note, keyed by File cell: %s", row.file)
    log.info("rows: %d log row(s) read, %d matched filters, %d distinct after keeping the latest per note",
             scanned, kept, len(latest))
    return list(latest.values())


def not_linked_in(root, rows_, pattern):
    """Keep rows whose live wiki note no file matching PATTERN links to (e.g. today's digests, so a
    newsletter can cover only notes it does not already cover)."""
    linked = set()
    for digest in sorted(root.glob(pattern)):
        for target in re.findall(r"wiki/[^)\s]+\.md", digest.read_text(errors="replace")):
            linked.add(target)
    out = [r for r in rows_ if r["path"] and r["path"] not in linked]
    log.info("not-linked-in %s: %d of %d row(s) not yet linked", pattern, len(out), len(rows_))
    return out


def week(day):
    year, number, weekday = day.isocalendar()
    monday = day - timedelta(days=weekday - 1)
    return {"year": year, "week": number, "monday": monday.isoformat(),
            "sunday": (monday + timedelta(days=6)).isoformat()}


def ingest_date(root, path):
    m = DATE_CONSUMED_RE.search((root / path).read_text(errors="replace"))
    if m:
        return m.group(1)
    added = subprocess.run(["git", "log", "--diff-filter=A", "--format=%as", "-1", "--", path],
                           cwd=root, capture_output=True, text=True).stdout.strip()
    return added or None


def reconcile(root, dry_run=False):
    path = root / LOG
    lines = path.read_text().splitlines()
    table = [i for i, line in enumerate(lines) if line.startswith("|")]
    inside = range(table[0], table[-1] + 1) if table else range(0)
    blank = {i for i in inside if not lines[i].strip()}
    kept = [line for i, line in enumerate(lines) if i not in blank]
    log.info("reconcile: %d log line(s), %d blank line(s) inside the table", len(lines), len(blank))

    wiki = Wiki(root)
    logged = parse("\n".join(kept))
    resolved = {wiki.resolve(r.file) for r in logged if r.activity in INGESTS}
    log.info("reconcile: %d live wiki note(s), %d logged ingest row(s) name a live note",
             len(wiki.live), len(resolved))
    today = date.today().isoformat()
    unlogged = [{"date": ingest_date(root, p) or today, "file": p, "activity": "ingest"}
                for p in wiki.live if p not in resolved]
    for item in unlogged:
        log.debug("no ingest row for %s, dated %s", item["file"], item["date"])
    missing = [{"date": r.date, "file": r.file} for r in logged
               if r.activity == "ingest" and wiki.resolve(r.file) is None]
    for item in missing:
        log.warning("ingest row names a note that no longer exists: %s | %s", item["date"], item["file"])

    new = render(unlogged)
    if not dry_run and (blank or new):
        path.write_text(insert_lines("\n".join(kept) + "\n", new))
    log.info("reconcile: %d ingest row(s) %s, %d missing%s", len(new),
             "would be appended" if dry_run else "appended", len(missing), " (dry run, log unchanged)" if dry_run else "")
    return {"dry_run": dry_run, "blank_lines_removed": len(blank), "ingest_rows_appended": len(new),
            "missing_count": len(missing), "missing": missing}


def _flag(args, name):
    if name not in args:
        return None
    i = args.index(name) + 1
    if i >= len(args):
        sys.exit(__doc__)
    return args[i]


def configure_logging():
    """Progress goes to stderr, so stdout stays the JSON the skills parse. KB_LOG_LEVEL=DEBUG shows every row."""
    level = getattr(logging, os.environ.get("KB_LOG_LEVEL", "").upper(), None)
    logging.basicConfig(level=level if isinstance(level, int) else logging.INFO, stream=sys.stderr,
                        format="%(asctime)s %(levelname)s [%(name)s] %(message)s", datefmt="%H:%M:%S")


def main(argv):
    configure_logging()
    cmd, args = (argv[0], argv[1:]) if argv else ("", [])
    root = Path.cwd()
    log.debug("command %r, args %r, root %s", cmd, args, root)
    if cmd == "append" and args[:1] == ["--rows"] and len(args) == 2:
        source = sys.stdin.read() if args[1] == "-" else Path(args[1]).read_text()
        out = append(root, json.loads(source))
    elif cmd == "append" and len(args) == 3:
        out = append(root, [{"date": args[0], "file": args[1], "activity": args[2]}])
    elif cmd == "rows":
        count = "--count" in args
        args = [a for a in args if a != "--count"]
        digests = _flag(args, "--not-linked-in")
        args = [a for a in args if a not in ("--not-linked-in", digests)] if digests else args
        activity = _flag(args, "--activity")
        since, until = _flag(args, "--since"), _flag(args, "--until")
        out = rows(root, _activities(activity.split(",")) if activity else None,
                   since and _iso(since, "--since"), until and _iso(until, "--until"))
        if digests:
            out = not_linked_in(root, out, digests)
        if count:
            by = {}
            for r in out:
                by[r["activity"]] = by.get(r["activity"], 0) + 1
            out = {"total": len(out), "by_activity": dict(sorted(by.items()))}
    elif cmd == "week" and len(args) <= 1:
        out = week(date.fromisoformat(_iso(args[0], "DATE")) if args else date.today())
    elif cmd == "reconcile" and args in ([], ["--dry-run"]):
        out = reconcile(root, dry_run=bool(args))
    else:
        sys.exit(__doc__)
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
