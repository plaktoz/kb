import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPLAY = Path(__file__).parent / "replay.py"


def line(name, **data):
    return json.dumps({"message": {"content": [{"type": "tool_use", "id": "x", "name": name, "input": data}]}})


class Replay(unittest.TestCase):
    def test_reports_calls_the_policy_gives_no_answer_to(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = os.path.realpath(tmp)
            (Path(root) / "raw").mkdir()
            transcript = Path(root) / "run.jsonl"
            transcript.write_text("\n".join([
                line("Bash", command="ls raw | head -3"),
                line("Bash", command="ls raw | head -3"),  # a repeat counts once
                line("Bash", command="python3 -c 'print(1)'"),
                line("Write", file_path=f"{root}/raw/a.md", content="x"),
                line("Write", file_path=f"{root}/data/investments.md", content="x"),
                line("Read", file_path="/etc/hosts"),  # other tools are ignored
                "not json",
            ]))
            out = subprocess.run([sys.executable, str(REPLAY), "--json", str(transcript)], cwd=root,
                                 capture_output=True, text=True, check=True)
            result = json.loads(out.stdout)
        self.assertEqual(result["calls"], 4)
        self.assertEqual(result["decisions"], {"allow": 2, "none": 2})
        self.assertEqual(sorted(r["tool"] for r in result["refused"]), ["Bash", "Write"])

    def test_groups_calls_by_stage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = os.path.realpath(tmp)
            sub = Path(root) / "abc" / "subagents"
            sub.mkdir(parents=True)
            scrape = sub / "agent-1.jsonl"
            scrape.write_text("\n".join([
                json.dumps({"type": "user", "message": {"content": "Scrape one article into the vault"}}),
                line("Bash", command="curl https://x.test"),
                line("Bash", command="ls raw"),
            ]))
            ingest = sub / "agent-2.jsonl"
            ingest.write_text("\n".join([
                json.dumps({"type": "user", "message": {"content": "You are a PKM ingest agent."}}),
                line("Bash", command="ls wiki"),
            ]))
            out = subprocess.run([sys.executable, str(REPLAY), "--json", str(scrape), str(ingest)], cwd=root,
                                 capture_output=True, text=True, check=True)
            result = json.loads(out.stdout)
        self.assertEqual(result["stages"], {"scrape": {"calls": 2, "refused": 1}, "ingest": {"calls": 1, "refused": 0}})
        self.assertEqual([r["stage"] for r in result["refused"]], ["scrape"])

    def test_no_transcript_prints_usage(self):
        out = subprocess.run([sys.executable, str(REPLAY), "no-such-session"], capture_output=True, text=True)
        self.assertNotEqual(out.returncode, 0)


if __name__ == "__main__":
    unittest.main()
