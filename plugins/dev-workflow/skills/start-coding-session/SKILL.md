---
name: "start-coding-session"
description: "Use at the start of a Claude Code session in a code repo, when the user says \"start session\", names the task to work on, or types /start-coding-session."
---

# Start a coding session

Goal: get the repo up to date, load only the context the task needs, put the work on the right branch, and give the user a short brief before any code is written. Explain in plain language. Do not assume the user reads code fluently.

The task, if given, is in $ARGUMENTS or the user's message.

The project's CLAUDE.md overrides these steps where they disagree (for example, docs-only changes that go straight to main).

## 1. Check the repo
- Confirm you are in a git repo (`git rev-parse --show-toplevel`). If not, say so and stop.
- Run `git status`. If there are uncommitted changes, list them in plain words and ask the user whether to commit them as WIP on their branch, stash them, or leave them. Do not discard anything.
- Run `git fetch`.

## 2. Load the code context
- CLAUDE.md is already loaded. Follow it.
- Read `docs/roadmap.md`. Its "Now" section at the top is the current state on one screen (in progress, next). Below it is the phase-by-phase build status (which phase is current, what is left in it, its "Done when" test). If the file does not exist, offer to create it from the template in the "Templates" section below, filled from the repo's other docs (if any) and what the repo shows.
- Older layout: if the repo still has `docs/progress.md` and the roadmap has no "Now" section, read progress.md as the current state, and offer once to fold it into a "Now" section (live items) and `docs/known-issues.md` (limitations). Never create a new progress.md.
- If the "Now" section and the phase lists disagree (for example "Now" names work the phases still show as not started), say so in the brief.
- If `docs/known-issues.md` exists, read only the entries for the area the task touches.
- Do not read the whole codebase. Read only the files the task needs, later.

## 3. Pick the task and the branch
- Task: from the user's message; otherwise propose the first item under "In progress" or "Next" in the roadmap's "Now" section and confirm with the user.
- If the task belongs to a later phase than the current one in roadmap.md, point it out in one line (it may still be fine, e.g. Phase 0 accounts in parallel).
- If the task already has a branch (named in the "Now" section or found with `git branch -a`): `git switch <branch>` then `git pull`.
  - Then bring in what merged into main since the branch was last updated: `git merge origin/main` (the fetch in step 1 made it current). Use merge, not rebase, so no force-push is ever needed.
  - If the merge has conflicts, stop. Tell the user in plain words which files conflict and what each side changed, and propose a resolution. Do not resolve them without the user's OK; `git merge --abort` gets back to the state before the merge.
  - If the merge brought in changes, run the tests once before starting the task, so failures from main are not blamed on the new work.
- Otherwise: `git switch main`, `git pull`, then `git switch -c <type>/<short-name>` where type is `feat`, `fix`, `refactor`, `docs` or `test`.
- Never work directly on main.

## 4. More context from the repo docs (only when needed)
- Read more only if the task needs design, business or product context (what to build, why, business rules, a spec), or if the user asks.
- Use the docs listed in the project's CLAUDE.md, typically `docs/blueprint.md` (target design), `docs/architecture.md` (what is built) and `docs/business-case.md` when present. Read only the section the task needs.

## 5. Brief the user (6 lines max)
- Phase: <current phase from roadmap.md, and what is left before its "Done when" passes>
- Branch: <name> (new or resumed)
- Now: <the in-progress line for this task from the roadmap's "Now" section>
- State: <what is done / left on this task, failing tests if any>
- Proposed first step: <one concrete step>
- Watch out: <a risk or open question, only if there is one>

If the task touches several files or the approach is unclear, suggest plan mode before coding. Wait for the user's go-ahead before writing code.

## Rules
- No destructive commands (reset --hard, push --force, branch -D, clean) without asking.
- Keep the brief short; details only if asked.

## Templates

### docs/roadmap.md
```markdown
# Technical roadmap (updated YYYY-MM-DD)

Where the build stands, phase by phase. Business reasoning lives in the other files of `docs/`; open limitations in known-issues.md. Each phase ends with a "Done when" test.

## Now (updated YYYY-MM-DD)
The current state, on one screen. Each wrap-up rewrites this section (replace, do not append; under about 25 lines).

**In progress**
- Branch `feat/<name>`: <done, left, failing tests>

**Next**
1. <next task>

Status: ✅ done · 🟡 in progress · ⬜ not started

| Phase | Status | Done when |
|---|---|---|
| 0. <name> | 🟡 | <test that proves the phase is finished> |
| 1. <name> | ⬜ | <...> |

## 0. <name> 🟡
- ✅ <item done>
- ⬜ <item left>
```

### docs/known-issues.md
```markdown
# Known issues

Limitations and gotchas not fixed yet. Read the entries for the area a task touches. Add an entry when one is found; remove it when it is fixed.

- <area>: <limitation, and the workaround if any>
```
