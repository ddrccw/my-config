# Authorship: Human-AI collaboration
# AI-Assisted-By: OpenAI Codex
# Updated: 2026-12-13
"""Run with python3 -B -m unittest discover -s Agent -p test_task_backups.py."""

import contextlib
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import task_backups as backups


class BackupReviews(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "records"
        self.copy = self.base / "copy"
        self.copy.write_text("private", encoding="utf-8")
        self.clock = 100 * backups.DAY

    def register(self, *paths):
        with patch("time.time", return_value=self.clock):
            return backups.record(self.root, paths)

    def check(self, elapsed, expected=0):
        out = io.StringIO()
        with patch("time.time", return_value=self.clock + elapsed), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(backups.check(self.root), expected)
        return out.getvalue()

    def test_local_storage_and_empty_check(self):
        with patch.dict(os.environ, {"CODEX_HOME": str(self.base)}, clear=True):
            self.assertEqual(backups.state_dir(), self.base / "task-backup-reviews")
            os.environ["AGENT_BACKUP_STATE_DIR"] = str(self.root)
            self.assertEqual(backups.state_dir(), self.root)
            self.assertEqual(self.check(0), "")
            self.assertFalse(self.root.exists())

    def test_boundary_and_one_reminder(self):
        os.utime(self.copy, (1, 1))
        key = self.register(self.copy)
        pending = self.root / (key + ".json")
        original = pending.read_bytes()
        self.assertEqual(self.check(30 * backups.DAY), "")
        result = self.check(30 * backups.DAY + 1)
        self.assertEqual(json.loads(result), {"id": key, "days": 30, "matching": 1,
                                              "unverified": 0})
        self.assertEqual(pending.read_bytes(), original)
        backups.mark(self.root, key, "reported")
        self.assertEqual(self.check(60 * backups.DAY), "")
        self.assertEqual(pending.with_suffix(".reported").read_bytes(), original)
        self.assertEqual(self.copy.read_text(encoding="utf-8"), "private")

    def test_resume_resets_only_the_selected_task(self):
        first = self.register(self.copy)
        other = self.base / "unrelated"
        other.mkdir()
        second = self.register(other)
        backups.mark(self.root, first, "reopened")
        self.clock += 50 * backups.DAY
        self.assertEqual(json.loads(self.check(0))["id"], second)
        backups.mark(self.root, second, "reported")
        fresh = self.register(self.copy)
        self.assertNotEqual(first, fresh)
        self.assertEqual(self.check(30 * backups.DAY), "")
        self.assertEqual(json.loads(self.check(31 * backups.DAY))["id"], fresh)
        backups.mark(self.root, second, "reopened")
        self.assertTrue((self.root / (second + ".reopened")).exists())
        self.assertEqual(self.copy.read_text(encoding="utf-8"), "private")

    def test_changed_and_missing_paths(self):
        folder = self.base / "folder"
        folder.mkdir()
        self.register(self.copy, folder)
        self.copy.write_text("new contents", encoding="utf-8")
        folder.rmdir()
        result = json.loads(self.check(31 * backups.DAY))
        self.assertEqual((result["matching"], result["unverified"]), (0, 2))

    def test_bad_record_does_not_hide_other_results(self):
        key = self.register(self.copy)
        (self.root / ("0" * 32 + ".json")).write_text("{", encoding="utf-8")
        self.assertEqual(json.loads(self.check(31 * backups.DAY, expected=1))["id"], key)
        with self.assertRaises(ValueError):
            backups.mark(self.root, "../copy", "reported")

    @unittest.skipIf(os.name == "nt", "Windows symlinks may require elevated permissions")
    def test_symlinks_are_not_registered_or_followed(self):
        link = self.base / "link"
        link.symlink_to(self.copy)
        with self.assertRaises(ValueError):
            self.register(link)
        self.register(self.copy)
        self.copy.rename(self.base / "saved")
        self.copy.symlink_to(self.base / "saved")
        self.assertEqual(json.loads(self.check(31 * backups.DAY))["unverified"], 1)
