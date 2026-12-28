"""Tests for main.LINE and write_entry."""

import tempfile
import unittest
from pathlib import Path

import main


class TestEntry(unittest.TestCase):
    def test_line_shape(self):
        self.assertIsInstance(main.LINE, str)
        self.assertTrue(1 <= len(main.LINE) <= 200, len(main.LINE))
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)

    def test_write_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            p1 = Path(tmp) / "a" / "entry.txt"
            p2 = Path(tmp) / "b" / "entry.txt"
            main.write_entry(p1)
            main.write_entry(p2)
            b1 = p1.read_bytes()
            b2 = p2.read_bytes()
            self.assertEqual(b1, b2)
            self.assertEqual(b1, (main.LINE + "\n").encode("utf-8"))
            self.assertTrue(b1.endswith(b"\n"))
            self.assertEqual(b1.count(b"\n"), 1)


if __name__ == "__main__":
    unittest.main()
