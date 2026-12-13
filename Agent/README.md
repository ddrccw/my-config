<!--
Authorship: Human-AI collaboration
AI-Assisted-By: OpenAI Codex
Updated: 2026-12-13
-->

# Agent Convention Management

`Agent/` is the my-config repository's source for Agent conventions shared
across machines. Git synchronizes it with the rest of the repository. The
default checkout is `~/my-config`, and the shared convention file is
`~/my-config/Agent/AGENTS.md`.

## File Responsibilities

| Content | Maintenance source | Read when |
| --- | --- | --- |
| Cross-machine language, metadata, credentials, authorization, and Git rules | [Agent/AGENTS.md](AGENTS.md) | Before every task, through the machine's global entry point |
| Local task backup reviews | [task_backups.py](task_backups.py) | [At task start and verified completion](#task-backup-review) |
| Requirements for maintaining this repository | [my-config/AGENTS.md](../AGENTS.md) | Working on my-config |
| General installation and connecting the shared conventions | [Agent/INSTALL.md](INSTALL.md) | Installing or reconnecting my-config |
| Environment rules and deployment workflows | The machine's maintenance repository or private local documentation | Required by the current environment |
| Project-specific rules and domain knowledge | The target project's instructions and documentation | Working on that project |

Keep each rule at its maintenance source and reference it from other entry
points. This directory does not store machine-specific authorization, access
paths, deployment instructions, operational records, or sensitive values.

## Using the Conventions on Another Machine

1. Clone or update the my-config repository.
2. Reference this repository's `Agent/AGENTS.md` from the global instruction entry point supported by the Agent application, using the actual path on that machine.
3. Confirm that the Agent has loaded the shared file before starting project work.

For a checkout at `~/my-config`, add the following to an existing instruction
entry point:

```text
Before starting work, read ~/my-config/Agent/AGENTS.md and follow its shared
cross-machine conventions. Continue to read the target project's AGENTS.md for
project-specific requirements.
```

For an Agent-led setup, give the Agent [INSTALL.md](INSTALL.md) and ask it to
carry out the instructions.

The directory is not loaded automatically by every Agent application. Connect
it through the application's supported instruction entry point. Preserve
existing local instructions and add the reference without replacing them.

## Task Backup Review

The agent runs [task_backups.py](task_backups.py) as part of the
[task instructions](AGENTS.md#task-backup-review). Idle devices do no work.
Updating the checkout and reloading the instructions enables the same
workflow on another device. Each environment keeps its own records.

Use Python 3.8 or newer. From the checkout root, choose the appropriate
command below. On Windows, `py -3` can replace `python3`.

| When | Command |
| --- | --- |
| Start a new task | `python3 -B Agent/task_backups.py check` |
| Resume work on a previously completed task | `python3 -B Agent/task_backups.py reopen ID` |
| Finish and verify a task with retained rollback copies | `python3 -B Agent/task_backups.py record -- PATH [PATH ...]` |
| After notifying the user about a due record | `python3 -B Agent/task_backups.py reported ID` |

The helper uses `$CODEX_HOME/task-backup-reviews` or, when unset,
`~/.codex/task-backup-reviews`. To choose another private local directory,
set `AGENT_BACKUP_STATE_DIR` to its absolute path outside any repository.
Keep these records out of version control and sync. If Python or the records
are unavailable, report the gap briefly and continue the requested work.
Skip state changes when writes are disallowed.

Only registered backups are covered. Registration returns an ID and stores
the completion time, absolute paths and file metadata in `ID.json`. Keep
secrets out of file names. The check creates nothing. After more than 30
elapsed days it compares metadata for the registered paths without walking
directories or reading backup contents. Output contains the ID, age and
counts. Missing, changed or inaccessible paths are unverified. A metadata
match cannot establish whether a copy is safe to remove.

Summarize due items without disclosing private paths. After reporting,
`reported` renames the local record to `ID.reported` to avoid repeating
that reminder. No command deletes a backup.

For resumed work, identify the relevant record by its previous ID or exact
backup paths in the private records. A conversation can contain several
tasks. Leave uncertain matches untouched. The `reopen` command moves a
pending or reported record to `ID.reopened`, ending the previous countdown.
Once the work is verified again, register the copies still retained under
a new ID. For example, resuming on day 25 and finishing on day 40 starts
the new 30-day window on day 40. The helper never reads chat history.

## Synchronization Workflow

Before editing, inspect the working tree and synchronize remote updates. Resolve
local changes safely first. Edit shared rules in `Agent/AGENTS.md`, review the
diff and check for sensitive data, then commit the completed and verified task
locally under the shared Git commit conventions. Push or otherwise publish to a
remote only with explicit user authorization. When using a task worktree,
commit there, integrate and verify the result, and only then remove the worktree.
After pulling on another machine, start a new session or reload instructions as
supported by the Agent application.

This directory manages convention documents only. It does not currently provide
automatic synchronization, modify global Agent instruction entry points, or
install files.
