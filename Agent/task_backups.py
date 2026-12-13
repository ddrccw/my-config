#!/usr/bin/env python3
# Authorship: Human-AI collaboration
# AI-Assisted-By: OpenAI Codex
# Updated: 2026-12-13
"""Review explicitly registered, local task backups without modifying them."""

import argparse
import json
import os
import re
import stat
import sys
import time
import uuid
from pathlib import Path

DAY = 86400


def state_dir():
    override = os.environ.get("AGENT_BACKUP_STATE_DIR")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    root = Path(override) if override else home / "task-backup-reviews"
    if not root.is_absolute() or root.is_symlink():
        raise ValueError("Use an absolute, private local directory")
    return root


def identity(path):
    info = path.lstat()
    if not (stat.S_ISREG(info.st_mode) or stat.S_ISDIR(info.st_mode)):
        raise ValueError("Expected a regular file or directory")
    return [info.st_dev, info.st_ino, info.st_mtime_ns, info.st_size]


def record(root, paths):
    # The clock starts at task completion. A copy can retain a much older mtime.
    entries = {str(p.absolute()): identity(p) for p in paths}
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    target = root / (uuid.uuid4().hex + ".json")
    with target.open("x", encoding="utf-8") as out:
        json.dump({"completed": time.time(), "entries": entries}, out)
    return target.stem


def check(root):
    try:
        files = sorted(root.iterdir())
    except FileNotFoundError:
        return 0
    now = time.time()
    errors = 0
    for file in files:
        if file.suffix != ".json":
            continue
        try:
            if not re.fullmatch(r"[0-9a-f]{32}", file.stem):
                raise ValueError
            if file.is_symlink() or not file.is_file():
                raise ValueError
            data = json.loads(file.read_text(encoding="utf-8"))
            completed = data["completed"]
            if not 0 < completed <= now:
                raise ValueError
            age = now - completed
            if age <= 30 * DAY:
                continue
            entries = data["entries"]
            if not isinstance(entries, dict) or not entries:
                raise ValueError
            matches = 0
            for name, original in entries.items():
                if not Path(name).is_absolute():
                    raise ValueError
                try:
                    matches += identity(Path(name)) == original
                except (OSError, ValueError):
                    pass
            print(json.dumps({"id": file.stem, "days": int(age // DAY),
                              "matching": matches, "unverified": len(entries) - matches}))
        except (OSError, KeyError, ValueError, TypeError):
            errors += 1
    if errors:
        print(f"Could not check {errors} local backup record(s)", file=sys.stderr)
    return int(bool(errors))


def mark(root, record_id, action):
    """Close one review window. A newly verified completion gets a fresh ID."""
    if not re.fullmatch(r"[0-9a-f]{32}", record_id):
        raise ValueError("Invalid record ID")
    target = root / (record_id + "." + action)
    if target.exists() or target.is_symlink():
        raise ValueError("Record already marked")
    sources = [".json", ".reported"] if action == "reopened" else [".json"]
    for suffix in sources:
        source = root / (record_id + suffix)
        if not source.is_symlink() and source.is_file():
            source.rename(target)
            return
    raise ValueError("Record not found")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("check", help="Read pending records without writing state")
    commands.add_parser("record", help="Register backups after verification").add_argument(
        "paths", type=Path, nargs="+")
    commands.add_parser("reported", help="Acknowledge a delivered reminder").add_argument("id")
    commands.add_parser("reopen", help="Stop the old clock when work resumes").add_argument("id")
    args = parser.parse_args()
    os.umask(0o077)
    try:
        root = state_dir()
        if args.action == "check":
            return check(root)
        if args.action == "record":
            print(record(root, args.paths))
        else:
            mark(root, args.id, "reopened" if args.action == "reopen" else "reported")
    except (OSError, ValueError) as error:
        print(f"Backup review failed ({type(error).__name__})", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
