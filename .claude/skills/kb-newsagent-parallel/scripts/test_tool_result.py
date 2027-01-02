import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parent / "tool_result.py"
SAMPLE = "Detailed Results:\n\nTitle: A  story\nID: a-00\nURL: https://x.test/a\nContent: body\n\nTitle: B story\nID: b-01\nURL: https://y.test/b\nContent: more\n"


class ToolResult(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(os.path.realpath(self.tmp.name))
        (self.root / "session/tool-results").mkdir(parents=True)
        (self.root / ".scratch").mkdir()
        self.saved = self.root / "session/tool-results/mcp-tavily-tavily_search-abc.txt"
        self.saved.write_text(SAMPLE)
        self.addCleanup(self.tmp.cleanup)

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=self.root, capture_output=True, text=True)

    def test_urls_lists_url_and_title(self):
        out = self.run_cli("urls", str(self.saved))
        self.assertEqual(out.stdout.splitlines(), ["https://x.test/a\tA story", "https://y.test/b\tB story"])
        self.assertIn("2 result(s) found", out.stderr)

    def test_slice_prints_a_window(self):
        self.assertEqual(self.run_cli("slice", str(self.saved), "0", "7").stdout.strip(), "Detaile")

    def test_scratch_files_are_readable(self):
        f = self.root / ".scratch/x.txt"
        f.write_text(SAMPLE)
        self.assertEqual(self.run_cli("urls", ".scratch/x.txt").returncode, 0)

    def test_other_files_are_refused(self):
        secret = self.root / "secret.txt"
        secret.write_text(SAMPLE)
        for target in (str(secret), "/etc/passwd", str(self.root / "session/tool-results/../../secret.txt"), "~/.ssh/id_rsa"):
            with self.subTest(target):
                out = self.run_cli("urls", target)
                self.assertNotEqual(out.returncode, 0)
                self.assertEqual(out.stdout, "")

    def test_bad_arguments_print_usage(self):
        self.assertNotEqual(self.run_cli("urls").returncode, 0)
        self.assertNotEqual(self.run_cli("slice", str(self.saved), "x").returncode, 0)


if __name__ == "__main__":
    unittest.main()
