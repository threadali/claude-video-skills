"""Tests for the restart rule in find_cuts.py. Standard library only.

Run from anywhere:  python scripts/test_find_cuts.py
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "video-edit-cut-list" / "scripts" / "find_cuts.py"


def rows(*lines):
    """Run the finder on two second captions and return its restart rows, plus the full output."""
    srt = "\n".join(f"{n + 1}\n00:00:{n * 2:02d},000 --> 00:00:{n * 2 + 1:02d},900\n{text}\n"
                    for n, text in enumerate(lines))
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "t.srt"
        path.write_text(srt, encoding="utf-8")
        out = subprocess.run([sys.executable, str(SCRIPT), str(path), "--keep"],
                             capture_output=True, text=True, check=True).stdout
    return [line for line in out.splitlines() if "| restart |" in line], out


class RestartRule(unittest.TestCase):
    def test_list_on_purpose_is_not_a_sure_cut(self):
        found, out = rows("You need a rag", "You need a pad", "You need a brush")
        self.assertEqual(len(found), 2)
        self.assertTrue(all("| check |" in r for r in found), found)
        self.assertIn("Sure cuts 0, saving 0.0 s", out)

    def test_list_with_full_stops_is_not_a_sure_cut(self):
        found, _ = rows("Check the rotor.", "Check the rotor bolts.")
        self.assertEqual(len(found), 1)
        self.assertIn("| check |", found[0])

    def test_dropped_line_is_a_sure_cut(self):
        found, _ = rows("Today I want to show you how to", "Today I want to show you how to stop a squeal.")
        self.assertEqual(len(found), 1)
        self.assertIn("| sure |", found[0])

    def test_line_dropped_with_dots_is_a_sure_cut(self):
        found, _ = rows("So the first...", "So the first thing is the rotor.")
        self.assertEqual(len(found), 1)
        self.assertIn("| sure |", found[0])

    def test_different_lines_are_not_restarts(self):
        found, _ = rows("Wipe the rotor.", "Then sand the pads.")
        self.assertEqual(found, [])


if __name__ == "__main__":
    unittest.main()
