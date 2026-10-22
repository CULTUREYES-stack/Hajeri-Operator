import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from publish_updates import publish


class JournalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "queue").mkdir()
        (self.root / "updates").mkdir()
        self.today = date(2026, 10, 22)

    def entry(self, day="2026-10-22", ready=True):
        text = ("<!-- ready-for-journal -->" if ready else "<!-- draft -->")
        text += f"\n# {day} — Observation\n\n## Evidence\nRecorded output.\n\n## Limitations\nNot reproduced.\n"
        path = self.root / "queue" / f"{day}.md"
        path.write_text(text)
        return path

    def test_dry_run_then_publish_is_idempotent(self):
        source = self.entry()
        original = source.read_bytes()
        self.assertEqual(publish(self.root, self.today), [source.name])
        self.assertTrue(source.exists())
        publish(self.root, self.today, apply=True)
        self.assertFalse(source.exists())
        self.assertEqual((self.root / "updates" / source.name).read_bytes(), original)
        self.assertIn(source.name, (self.root / "updates" / "README.md").read_text())
        self.assertEqual(publish(self.root, self.today, apply=True), [])

    def test_drafts_and_future_entries_wait(self):
        self.entry(ready=False)
        future = self.entry("2026-10-23")
        self.assertEqual(publish(self.root, self.today, apply=True), [])
        self.assertTrue(future.exists())

    def test_conflict_aborts_before_any_move(self):
        older = self.entry("2026-10-21")
        duplicate = self.entry()
        (self.root / "updates" / duplicate.name).write_text("Existing evidence")
        with self.assertRaises(ValueError):
            publish(self.root, self.today, apply=True)
        self.assertTrue(older.exists())
        self.assertTrue(duplicate.exists())

    def test_missing_evidence_rejected(self):
        source = self.entry()
        source.write_text(source.read_text().replace("Recorded output.", ""))
        with self.assertRaises(ValueError):
            publish(self.root, self.today, apply=True)
        self.assertTrue(source.exists())

    def test_symlink_rejected(self):
        target = self.root / "private.md"
        target.write_text("Private material")
        (self.root / "queue" / "2026-10-22.md").symlink_to(target)
        with self.assertRaises(ValueError):
            publish(self.root, self.today, apply=True)


if __name__ == "__main__":
    unittest.main()
