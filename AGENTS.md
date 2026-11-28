<!--
Authorship: Human-AI collaboration
AI-Assisted-By: OpenAI Codex
Updated: 2026-11-28
-->

# my-config Repository Conventions

Before starting work, read the shared cross-machine conventions in
[Agent/AGENTS.md](Agent/AGENTS.md). This file adds requirements specific to this
repository.

Maintain language, attribution, credential protection, general authorization,
and Git rules in `Agent/AGENTS.md`. Environment-specific instructions continue
to come from the current machine's global entry point.

- This repository is hosted on GitHub. Apply the shared public-content and credential rules to configuration, scripts, documentation, and commit messages.
- Keep machine-specific authorization, access paths, deployment instructions, and operational records in the machine's maintenance repository or private local files outside this checkout.
- Share root-level configuration across platforms whenever possible. Prefer capability detection and machine-local overrides. Add platform-specific configuration only when shared configuration cannot handle the difference.
- Use `~/.zshenv.local` for machine-local Zsh environment configuration; the shared `.zshenv` loads it. Use `~/.zprofile.local` for login settings and `~/.zshrc.local` for interactive settings. `~/.zsh_profile` is deprecated and is loaded only as a compatibility fallback when `.zshenv.local` does not exist. Remove it after migration. Do not track these local files or copy their sensitive values into the repository.
