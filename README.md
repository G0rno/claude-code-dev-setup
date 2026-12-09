# claude-code-dev-setup

A shareable [Claude Code](https://code.claude.com) setup for coding projects:

- **Session skills**: `/start-coding-session` and `/wrap-up-coding-session` (branch, roadmap, checks, PR workflow).
- **Reply style**: chat replies in Simplified Technical English (STE), set as an output style.
- **Style reminder hook**: a one-line STE reminder on each message, so the style does not drift.
- **Global rules**: a CLAUDE.md with default development rules.
- **Permission rules**: deny and ask rules for secrets and destructive git commands.

![Git workflow: from a new branch to a merge into main](docs/git-workflow.svg)

The diagram shows the git workflow that the session skills follow. GitHub is on the left, your computer is on the right.

The skills, output style and hook are a plugin. CLAUDE.md and permissions cannot ship in a plugin, so they are templates in `config/`.

## Install

Requirements: Claude Code, `git`, `python3`, and the `gh` CLI (logged in) for the session skills.

**1. Install the plugin**

```bash
claude plugin marketplace add G0rno/claude-code-dev-setup
```

```bash
claude plugin install dev-workflow@dev-setup
```

**2. Install the recommended plugins (optional)**

```bash
claude plugin install context7@claude-plugins-official
```

```bash
claude plugin install security-guidance@claude-plugins-official
```

**3. Merge the settings**

This adds the permission rules and selects the STE output style. It keeps all your existing settings and saves a copy as `settings.json.before-merge`.

```bash
git clone https://github.com/G0rno/claude-code-dev-setup.git
```

```bash
python3 claude-code-dev-setup/scripts/merge-settings.py --dry-run
```

```bash
python3 claude-code-dev-setup/scripts/merge-settings.py
```

If you already have an `outputStyle`, the script keeps yours. Add `--overwrite` to replace it.

**4. Add the global rules**

If you have no `~/.claude/CLAUDE.md`, copy the template:

```bash
cp -n claude-code-dev-setup/config/CLAUDE.md ~/.claude/CLAUDE.md
```

If you already have one, copy the sections you want from [`config/CLAUDE.md`](config/CLAUDE.md) into it by hand.

**5. Start a new session**

Settings, the output style and CLAUDE.md load at session start. Check that the output style picker shows `dev-workflow:STE`.

## Update

```bash
claude plugin marketplace update dev-setup
```

## Repository layout

| Path | Content |
|---|---|
| `.claude-plugin/marketplace.json` | The marketplace that lists the plugin |
| `plugins/dev-workflow/skills/` | The two session skills |
| `plugins/dev-workflow/output-styles/ste.md` | The STE reply style |
| `plugins/dev-workflow/hooks/hooks.json` | The reminder hook |
| `config/CLAUDE.md` | Global development rules (template) |
| `config/settings.example.json` | Permission rules, output style, plugins |
| `scripts/merge-settings.py` | Safe merge into `~/.claude/settings.json` |
| `docs/git-workflow.svg` | The git workflow diagram |
| `scripts/gen-git-workflow-svg.py` | Generates the diagram. Edit its step list, then run it. |
| `docs/how-it-works.md` | How the layers, rules, skills and plugins fit together |
| `docs/reply-style.md` | The STE rules and why they look like this |
| `docs/enforcing-the-style.md` | Output style vs hooks vs CLAUDE.md |

## Develop

```bash
python3 -m unittest discover tests
```

```bash
claude plugin validate .
```
