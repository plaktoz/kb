#!/usr/bin/env python3
"""List what a saved search result contains, so agents need no inline Python to read it.

  tool_result.py urls FILE            one "URL<TAB>title" line per result in a saved tavily_search / tavily_extract result
  tool_result.py slice FILE N [M]     print characters N to N+M (default 3000) of FILE

Claude Code saves a large tool result to .../tool-results/<name>.txt and gives the path. FILE must be such a file
(or a file under .scratch/); any other path is refused. Read-only. Standard library only.
"""
import logging
import os
import re
import sys
from pathlib import Path

log = logging.getLogger("tool_result")
ALLOWED = re.compile(r"(?:^|/)tool-results/[^/]+\.txt$")
RESULT = re.compile(r"^Title:[ \t]*(?P<title>.*)\n(?:ID:.*\n)?URL:[ \t]*(?P<url>\S+)", re.M)


def open_result(name):
    path = Path(name).expanduser().resolve()
    scratch = (Path.cwd() / ".scratch").resolve()
    if not (ALLOWED.search(path.as_posix()) or scratch in path.parents):
        sys.exit(f"refused: {name} is not a saved tool result or a file under .scratch/")
    if not path.is_file():
        sys.exit(f"no such file: {name}")
    return path.read_text(errors="replace")


def urls(text):
    found = [(m["url"], " ".join(m["title"].split())[:120]) for m in RESULT.finditer(text)]
    log.info("%d result(s) found", len(found))
    return found


def main(argv):
    logging.basicConfig(level=getattr(logging, os.environ.get("KB_LOG_LEVEL", "INFO").upper(), logging.INFO),
                        stream=sys.stderr, format="%(asctime)s %(levelname)s [%(name)s] %(message)s", datefmt="%H:%M:%S")
    if len(argv) == 2 and argv[0] == "urls":
        for url, title in urls(open_result(argv[1])):
            print(f"{url}\t{title}")
    elif argv[:1] == ["slice"] and len(argv) in (3, 4) and all(a.isdigit() for a in argv[2:]):
        start = int(argv[2])
        length = int(argv[3]) if len(argv) == 4 else 3000
        print(open_result(argv[1])[start:start + length])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
