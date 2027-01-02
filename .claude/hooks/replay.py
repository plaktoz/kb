#!/usr/bin/env python3
"""Replay a finished run's tool calls through pipeline_policy, so a fix can be checked offline for $0.

  replay.py SESSION_ID_OR_JSONL...   replay every Bash, Write and Edit call in those sessions (subagents included)
  replay.py --json ...               print the result as JSON

A session id is looked up under ~/.claude/projects/<this repo>/. Each distinct call is decided once. The output lists
the calls the policy gives no answer to: in a headless run those are the calls that would be refused. Run it from
the repo root. Standard library only. Tests: python3 -m unittest discover -s .claude/hooks
"""
import glob
import json
import os
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import pipeline_policy as pp  # noqa: E402


def transcript_files(arg):
    if arg.endswith(".jsonl") and os.path.isfile(arg):
        return [arg]
    slug = os.getcwd().replace("/", "-").replace(".", "-")
    base = os.path.expanduser(f"~/.claude/projects/{slug}/")
    return sorted(glob.glob(f"{base}{arg}.jsonl") + glob.glob(f"{base}{arg}/**/*.jsonl", recursive=True))


def calls(paths):
    """Yield (agent_or_None, event) for each distinct Bash, Write and Edit call."""
    seen = set()
    for path in paths:
        agent = "subagent" if "/subagents/" in path else None
        for line in open(path, errors="replace"):
            if '"tool_use"' not in line:
                continue
            try:
                content = (json.loads(line).get("message") or {}).get("content")
            except ValueError:
                continue
            for block in content if isinstance(content, list) else []:
                if block.get("type") != "tool_use" or block.get("name") not in ("Bash", "Write", "Edit", "MultiEdit"):
                    continue
                data = block.get("input") or {}
                key = (block["name"], data.get("command") or data.get("file_path"))
                if key in seen:
                    continue
                seen.add(key)
                yield agent, {"tool_name": block["name"], "tool_input": data, "cwd": os.getcwd()}


def replay(paths, root):
    counts, refused = Counter(), []
    for agent, event in calls(paths):
        decision, reason = pp.decide(event, root)
        counts[decision or "none"] += 1
        if decision is None:
            data = event["tool_input"]
            refused.append({"agent": agent, "tool": event["tool_name"], "reason": reason,
                            "target": (data.get("command") or data.get("file_path") or "")[:300]})
    return {"calls": sum(counts.values()), "decisions": dict(counts), "refused": refused}


def main(argv):
    as_json = "--json" in argv
    paths = [p for a in argv if a != "--json" for p in transcript_files(a)]
    if not paths:
        sys.exit(__doc__)
    result = replay(paths, os.getcwd())
    if as_json:
        print(json.dumps(result, indent=1))
        return
    print(f"{result['calls']} distinct calls from {len(paths)} transcript file(s): {result['decisions']}")
    for r in result["refused"]:
        print(f"  NO ANSWER ({'agent' if r['agent'] else 'main'}) {r['reason'][:60]} | {r['target'][:110]!r}")


if __name__ == "__main__":
    main(sys.argv[1:])
