<!--
Authorship: Human-AI collaboration
AI-Assisted-By: OpenAI Codex
Updated: 2026-11-28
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
