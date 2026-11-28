<!--
Authorship: Human-AI collaboration
AI-Assisted-By: OpenAI Codex
Updated: 2026-11-28
-->

# Shared Cross-Machine Agent Conventions

This file is the single source of truth for conventions shared across machines
and projects. It is synchronized through the my-config repository. Update shared
conventions here instead of maintaining separate copies on each machine.

- Communicate with the user in Chinese by default. Report the outcome, essential evidence, and unfinished work.
- Prefer English when creating or substantially revising documentation. Follow an existing project language policy, a clear convention in neighboring documents, or an explicit user request. Keep each document internally consistent.
- Before starting work, read the target project's `AGENTS.md` and relevant documentation. Check Git status before editing and preserve existing changes.
- Explicit user instructions take precedence over this file. Keep project-specific conventions in the corresponding project. Resolve scope conflicts before proceeding and never overwrite user changes without authorization.
- Work within the user's authorization. Saving a deployment script does not authorize running it. Do not push to a remote without explicit authorization.
- Perform verification appropriate to the change and report checks that were skipped or failed.
- Treat all committed content as public. Never commit passwords, tokens, API keys, private keys, pairing codes, or real `.env` files. Keep sensitive values outside the repository and use placeholders in examples.
- Keep shared conventions in this file, project procedures in project documentation, and machine paths, addresses, runtime state, and local configuration in environment-specific documentation or files outside the repository.
- Prefer `~`, relative paths, or environment variables for cross-machine paths. Verify actual paths and available capabilities before use.
- Do not store session transcripts, caches, authentication data, or an Agent application's entire configuration directory here.
- After a task completes and its result is verified, promptly remove temporary task directories and files created for it, such as download logs, PID files, exit-status files, and commit-message files. Preserve deliverables, deployment scripts, persistent service data and logs, and files the user asks to retain.

## Authorization for Container-Based Host Administration

- Using Docker or another container runtime to obtain host administrator/root access requires the user's explicit approval of that execution method and the concrete task scope before use. This includes creating or reusing a maintenance container with host filesystem mounts, host namespaces, elevated capabilities, or a Docker socket for host administration, even for read-only diagnostics.
- Complete preparation that does not require this access first. Before requesting approval, explain why this route is needed, the host paths and services involved, the intended reads or changes, the mounts and permissions required, and how temporary resources will be cleaned up. Wait for an explicit user response before using the route.
- General authorization to complete a task does not authorize this execution method. Existing Docker access, saved command allowlists, automatic tool approval, and a failed or password-protected `sudo`/SSH attempt do not replace the user's explicit approval. Do not silently switch to a container-based host administration route after a permission failure.
- Approval remains valid for the agreed task and scope; do not ask again for each command within that scope. Obtain new approval for a new task or an expansion of the agreed purpose, host access, or privileges. Ordinary Docker operations that do not use a container as a route to host administrator access follow the usual task authorization rules.

## Document Header Metadata

When creating or modifying a document with AI assistance, maintain authorship
and update metadata at the beginning of the file, before the main heading. Use
an HTML comment in Markdown:

```markdown
<!--
Authorship: Human-AI collaboration
AI-Assisted-By: OpenAI Codex
Updated: 2026-09-06
-->
```

- Set `Authorship` to the actual authorship mode. Use `Human-AI collaboration` for human-AI collaboration, and do not represent existing human-authored content as AI-authored.
- Set `AI-Assisted-By` to the AI tool that actually participated. The example applies to OpenAI Codex. Name other tools accurately and preserve existing attribution.
- Set `Updated` to the actual modification date in `YYYY-MM-DD` format. Do not copy the example date unchanged. Read-only inspection does not require a date update.
- Update existing metadata instead of inserting a duplicate. Preserve existing copyright, license, and author notices; place this metadata immediately after them when necessary.
- For scripts and configuration formats that support comments, use the format's native comment syntax. Keep a script's shebang on the first line. For formats that do not support comments, record the metadata in accompanying documentation.

## Git Worktree Isolation

- Before starting an editing task, inspect the branch, `git status --short`, the working-tree and staged diffs, and `git worktree list`. If the checkout already contains uncommitted changes belonging to another task or with unclear ownership, treat them as a sign of possible concurrent work and use a task-specific Git worktree on a dedicated branch before editing. This includes staged changes, unstaged changes, and untracked files reported by Git; the rule applies whether the new task adds files or edits existing ones.
- When the checkout is clean, work directly in the current checkout by default. Commits that have not been pushed do not count as uncommitted changes. When continuing the current task, keep using its existing checkout or assigned worktree if the pending changes are known to belong to that task; do not create another worktree merely because its own changes are uncommitted. Read-only inspection does not require a task worktree.
- When a worktree is needed, choose an explicit base commit and a unique task branch and directory. Keep independent tasks that require isolation in separate worktrees and branches. Switching branches in a shared directory does not isolate its files or staging area.
- Place task worktrees outside existing repository checkouts and follow the environment's storage and directory-permission rules. Verify that worktree paths and Git metadata resolve in the environment that runs the task, especially across host/container path mappings. Keep machine-specific paths in environment documentation.
- A new worktree does not automatically include another checkout's uncommitted or untracked files. Preserve those files and its staging area. Do not switch, stash, reset, or clean another session's checkout to prepare a task. If the task depends on uncommitted work, arrange a scoped handoff or wait for integration before using it.
- Perform edits, builds, tests, staging, and authorized commits in the chosen task checkout; when using an isolated worktree, keep those operations there. Check command working directories, absolute paths, and symlink targets so that writes reach the intended checkout. Preserve installed shared entry points instead of redirecting them to a temporary task worktree. Serialize staging and commits in a shared checkout, and recheck the branch and diffs to avoid including another task's changes.
- When using a task worktree, complete the required checks and make the task's local commits there before integration, following the Git commit conventions below. Do not move completed changes back to another checkout as an uncommitted patch merely to delete the worktree. If the user explicitly requests uncommitted changes, retain the task worktree and report its path.
- Serialize integration into a destination checkout. Before integrating task commits, or an uncommitted patch explicitly requested by the user, recheck the destination branch, HEAD, working-tree diff, and staged diff. Preserve unrelated and intervening changes, resolve overlapping changes deliberately, and verify the integrated result. Creating or integrating a worktree does not authorize remote publication.
- Worktrees isolate checkout files and staging areas, not shared runtime resources. Coordinate writes to the same container, deployment directory, database, port, or other shared service, and serialize conflicting operations even when their code changes use separate worktrees.
- After the task's changes have been committed locally, integrated, and verified, remove only the current task's unused worktree and branch when no session still uses them and no changes would be lost. Retain worktrees containing uncommitted or unmerged work; report the retained path, branch, and remaining work. Never force-remove another task's worktree or perform blanket cleanup.

## Git Commit Conventions

- A request to make changes authorizes local commits of that task's completed and verified work by default, including code, documentation, configuration, and shared conventions. Make those local commits without asking again unless the user explicitly requests uncommitted changes or otherwise limits the scope. This standing authorization covers only the current task's changes, not unrelated pending work. Local commit authorization does not authorize a push or other remote publication; those still require explicit user authorization.
- Before editing and committing, inspect the current branch, `git status --short`, the working-tree diff, and the staged diff. Identify existing user changes. Commit only changes within the current task, do not include unrelated work, and do not clear the user's staging area.
- Stage by file or hunk. Avoid `git add .` and `git add -A` unless all resulting changes have been reviewed. When a file contains unrelated changes, stage only the current task's changes. Clarify the scope if they cannot be separated reliably.
- Before committing, inspect `git diff --cached` and run `git diff --cached --check`. Confirm that the staged changes contain no secrets, temporary files, accidental deletions, or unrelated formatting changes. Run checks appropriate to the change and do not bypass commit hooks.
- Give each commit one complete purpose. Commit related code, necessary tests, and documentation together, without mixing unrelated changes.
- Follow the target repository's existing commit-message format and language. Chinese is not required. When no convention exists, use `<type>: <concise summary>`. Common types include `feat`, `fix`, `docs`, `refactor`, `test`, and `chore`. State the concrete change in the summary; explain the reason and verification in the body when useful.
- For AI-assisted commits, append `AI-Assisted-By: <actual tool name>` accurately at the end of the body. Do not fabricate human authorship or review, alter Git author configuration without authorization, or invent a `Co-authored-by` identity.
- For multiline commit messages, use a message file with `git commit -F` so that newlines remain intact and shell expansion or escape sequences are not written accidentally.
- Without explicit authorization, do not amend existing commits, rewrite history, force-push, or run cleanup or reset operations that could discard changes.
- After committing, inspect the commit and working-tree status. Report the short hash, summary, verification results, push status, and any remaining changes.

Example commit message:

```text
docs: add shared Agent commit conventions

Define staging scope, pre-commit checks, and commit-message formatting.
Verification: reviewed the staged diff and checked whitespace errors.

AI-Assisted-By: OpenAI Codex
```

Always replace the example verification result with the checks actually run.
