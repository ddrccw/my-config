<!--
Authorship: Human-AI collaboration
AI-Assisted-By: OpenAI Codex
Updated: 2026-11-28
-->

# Configuration Sync

Synchronize development environment configurations across different platforms.

## macOS/Linux Installation

Install all configurations directly:

```bash
curl https://raw.githubusercontent.com/ddrccw/my-config/master/install.sh | bash
```

Or clone and run manually:

```bash
git clone git@github.com:ddrccw/my-config.git
cd my-config
chmod +x install.sh
./install.sh
```

## Windows Installation

### One-liner Installation (Recommended)

Install directly from PowerShell:

```powershell
iex (iwr "https://raw.githubusercontent.com/ddrccw/my-config/master/install.ps1" -UseBasicParsing).Content
```

Or from Command Prompt:

```cmd
powershell -ExecutionPolicy Bypass -Command "iex (iwr 'https://raw.githubusercontent.com/ddrccw/my-config/master/install.ps1' -UseBasicParsing).Content"
```

### Manual Installation

For Windows users with PowerShell:

```powershell
git clone git@github.com:ddrccw/my-config.git
cd my-config
./install.ps1
```

Or using HTTPS:

```powershell
git clone https://github.com/ddrccw/my-config.git
cd my-config
./install.ps1
```

### Windows Prerequisites

- **Git**: Download from [git-scm.com](https://git-scm.com/download/win)
- **GVim** (optional): For vim configuration and plugins

## What Gets Configured

### macOS/Linux (install.sh)
- **tmux**: Terminal multiplexer configuration and plugins
- **vim**: Editor configuration and plugins
- **zsh**: Shell configuration
- **git**: Version control settings
- **lldb**: Debugger configuration
- **aria2**: Download manager settings
- **pip**: Python package manager configuration

### Windows (install.ps1)
- **git**: Version control settings (`.gitconfig`, `.gitignore_global`)
- **vim/gvim**: Editor configuration and plugins (`.vimrc`, `.vim`)
- **PowerShell**: Profile configuration (if available)

## Important Notes

⚠️ **Warning**: These scripts will overwrite existing local configurations. Backups are created automatically where possible.

- The installation will create symbolic links to the configuration files
- Existing configurations are backed up with `.backup` extension
- Run the scripts from any directory - they will handle paths automatically

## Platform Differences

The Windows PowerShell script (`install.ps1`) focuses on cross-platform tools and skips Unix-specific configurations like tmux and zsh, making it suitable for Windows development environments.

Environment-specific installation workflows belong in the machine's maintenance
repository or private local documentation. Follow that environment's instructions
before using these general installers.

## Local Overrides

Keep reusable configuration in the repository and machine-only values in local
files outside it. The shared Zsh configuration loads `~/.zshenv.local` for
environment settings, `~/.zprofile.local` for login settings, and
`~/.zshrc.local` for interactive settings. These local files are ignored by Git.

`~/.zsh_profile` is a deprecated compatibility fallback, loaded only when
`~/.zshenv.local` does not exist. Merge its settings into the appropriate local
files before removing it. Optional tools are initialized only when available;
a missing `~/.local/bin/env` is skipped.

Keep deployment paths, machine-specific authorization, and operational records
in the relevant environment documentation. Configuration should use capability
checks and local overrides whenever possible.

## Repository privacy

This repository is hosted on GitHub. Treat all committed content as public:
never include passwords, tokens, API keys, private keys, or other sensitive
information in configuration, documentation, or commit messages. Use environment
variables or machine-local files outside the checkout, and review staged changes
before committing. Example values must be placeholders.

Repository working conventions are maintained in [AGENTS.md](AGENTS.md).

## Shared Agent Conventions

Cross-machine Agent conventions are maintained in
[Agent/AGENTS.md](Agent/AGENTS.md) and synchronized with this repository. See
[Agent/README.md](Agent/README.md) for setup and synchronization instructions,
or give [Agent/INSTALL.md](Agent/INSTALL.md) directly to an Agent to install
my-config and connect the shared conventions.
