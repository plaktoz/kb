#!/usr/bin/env python3
"""Replay a finished run's tool calls through pipeline_policy, so a fix can be checked offline for $0.

  replay.py SESSION_ID_OR_JSONL...   replay every Bash, Write and Edit call in those sessions (subagents included)
  replay.py --json ...               print the result as JSON
  replay.py --by-stage ...           group the calls by pipeline stage (news, scrape, ingest, finalize, main)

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


# A subagent's stage comes from a phrase in its first prompt; calls with none of these are "main".
STAGES = (("news", "news search agent"), ("scrape", "Scrape one article"), ("ingest", "PKM ingest agent"),
          ("finalize", "Append these rows to kbm.log.md"))


def stage_of(path):
    """The stage a transcript belongs to: a subagent by the phrase in its prompt, the session file itself as main."""
    if "/subagents/" not in path and "/workflows/" not in path and path.count("/") and not os.path.basename(path).startswith("agent-"):
        return "main"
    head = ""
    with open(path, errors="replace") as f:
        for line in f:
            head += line
            if len(head) > 20000:
                break
    return next((name for name, phrase in STAGES if phrase in head), "other")


def transcript_files(arg):
    if arg.endswith(".jsonl") and os.path.isfile(arg):
        return [arg]
    slug = os.getcwd().replace("/", "-").replace(".", "-")
    base = os.path.expanduser(f"~/.claude/projects/{slug}/")
    return sorted(glob.glob(f"{base}{arg}.jsonl") + glob.glob(f"{base}{arg}/**/*.jsonl", recursive=True))


def calls(paths):
    """Yield (agent_or_None, event, stage) for each distinct Bash, Write and Edit call."""
    seen = set()
    for path in paths:
        agent = "subagent" if "/subagents/" in path else None
        stage = stage_of(path)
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
                yield agent, {"tool_name": block["name"], "tool_input": data, "cwd": os.getcwd()}, stage


def replay(paths, root):
    counts, refused, stages = Counter(), [], {}
    for agent, event, stage in calls(paths):
        decision, reason = pp.decide(event, root)
        counts[decision or "none"] += 1
        row = stages.setdefault(stage, {"calls": 0, "refused": 0})
        row["calls"] += 1
        if decision is None:
            row["refused"] += 1
            data = event["tool_input"]
            refused.append({"agent": agent, "stage": stage, "tool": event["tool_name"], "reason": reason,
                            "target": (data.get("command") or data.get("file_path") or "")[:300]})
    return {"calls": sum(counts.values()), "decisions": dict(counts), "stages": stages, "refused": refused}


def main(argv):
    as_json, by_stage = "--json" in argv, "--by-stage" in argv
    paths = [p for a in argv if not a.startswith("--") for p in transcript_files(a)]
    if not paths:
        sys.exit(__doc__)
    result = replay(paths, os.getcwd())
    if as_json:
        print(json.dumps(result, indent=1))
        return
    print(f"{result['calls']} distinct calls from {len(paths)} transcript file(s): {result['decisions']}")
    if by_stage:
        for name, row in sorted(result["stages"].items()):
            print(f"  {name:9s} {row['calls']:4d} calls, {row['refused']} with no answer")
    for r in result["refused"]:
        print(f"  NO ANSWER [{r['stage']}] {r['reason'][:60]} | {r['target'][:110]!r}")


if __name__ == "__main__":
    main(sys.argv[1:])
