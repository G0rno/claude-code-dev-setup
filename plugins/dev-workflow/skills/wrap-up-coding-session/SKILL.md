---
name: "wrap-up-coding-session"
description: "Use when the user ends or pauses work in a Claude Code session on a code repo: \"wrap up\", \"end session\", \"let's stop here\", or /wrap-up-coding-session."
---

# Wrap up a coding session

Goal: nothing is left only on the laptop, the next session knows exactly where things stand, and the user gets a short report. Explain in plain language. Do not assume the user reads code fluently.

The project's CLAUDE.md overrides these steps where they disagree (for example, docs-only changes that go straight to main, or status docs that go in the feature's last PR).

## 1. Run the checks
- Run lint, type checks and tests with the commands in CLAUDE.md.
- Keep the actual results (pass/fail counts, failing test names) for the report. Never claim a pass you did not see.

## 2. Finished or WIP?
- Finished = the task's acceptance criteria are met and all checks pass.
- Otherwise it is WIP. If unclear, ask the user in one question.
- Never skip, weaken or delete a test to make the work count as finished.

## 3. Update the "Now" section of docs/roadmap.md (overwrite, do not append)
- Rewrite the section so it describes the situation now, on one screen (under about 25 lines): in progress (branch + what's left + failing tests + what waits on the user), next (in order), and today's date in its heading.
- Remove lines that are no longer true. Finished work leaves "Now": it is ticked in the phase lists (3b), and its detail stays in git history and decisions.md. No history in "Now".
- Known issues: add a limitation or gotcha found this session to `docs/known-issues.md` (create it if missing), and remove entries this session fixed.
- Older layout: if the repo still has `docs/progress.md` and no "Now" section, update progress.md the same way (in progress, next, known issues only, no history), and offer once to fold it into the roadmap. Never create a new progress.md.

## 3b. Update the roadmap's phase lists (only when the big picture moved)
- Update it when this session finished or started a roadmap item, changed a phase's status, moved an item to another phase, or added or dropped one. Skip it for work inside an item that does not change its status.
- Edit in place: tick items (⬜ → 🟡 → ✅), update the phase table (status, "current" marker), and the updated date. A phase is ✅ only when its "Done when" test has actually passed; say so in the report.
- Keep it a plan, not a log: no session details (they go in git history).
- If `docs/roadmap.md` does not exist, skip steps 3 and 3b and mention it in the report.

## 4. Record technical decisions
- If a technical decision was made this session (library, architecture, data model, approach), append it to `docs/decisions.md` (create it if missing):
```markdown
## YYYY-MM-DD: <decision>
- **Why:** <reason>
- **Alternatives rejected:** <option: why not>
- **Consequences:** <what this commits us to>
```
- Append only. Never edit past entries.

## 5. Commit and push
- Never commit on main. If on main, create a branch first (`git switch -c <type>/<name>`).
- Run `git status` and stage files explicitly. Never stage `.env`, secrets, credentials or large generated files; if one shows up, stop and tell the user.
- Message:
  - WIP: `wip: <what's in progress>, <what's left or failing>`
  - Finished: `feat: ...`, `fix: ...`, `refactor: ...`, `docs: ...` or `test: ...`
- Push (`git push -u origin <branch>` the first time, `git push` after). Never force-push without asking.

## 6. Pull request
- Check for an existing PR on the branch: `gh pr view --json number,state,isDraft,url`.
- If WIP:
  - No PR yet: `gh pr create --draft` with a title starting with "WIP:", a plain-language summary of the goal, and what is left. A draft PR cannot be merged by mistake, and CI runs on every push.
  - Draft PR exists: the push already updated it. Nothing else to do.
  - Check CI with `gh pr checks` and report the result. A failing check on WIP is information, not a blocker.
- If finished:
  - Draft PR exists: update its title and body (what changed and why, how it was tested, any risks), then `gh pr ready` to take it out of draft.
  - No PR yet: `gh pr create` with a title, a plain-language summary (what changed and why), how it was tested, and any risks.
  - Check CI with `gh pr checks` and report the result.
- Ask the user before merging. On the user's approval and with CI green: `gh pr merge --squash --delete-branch`, then `git switch main` and `git pull`.

## 7. Project docs (only if something changed at project level)
- Project level = a milestone reached (including a roadmap phase marked ✅), a business or product decision, a scope change, or a new project-level next step.
- Project-level status lives in `docs/` only, nothing else to update: roadmap.md, known-issues.md and decisions.md (steps 3 to 4), plus `docs/architecture.md` when a component was added, removed or changed.
- If nothing changed at project level, skip this step.

## 7b. Clean up merged branches (always ask first)
- List the local branches other than main, and check each one's pull request with `gh pr list --head <branch> --state all --json number,state`.
- A branch is safe to delete only if its PR is MERGED and the branch has no commits pushed after the merge (`git log origin/main..<branch>` shows only the PR's own commits, or `git cherry` finds nothing new). Leave alone any branch with an open PR, no PR, or later commits, and name it in the report.
- In the report, add a line: "Branches: <names> are merged and can be deleted. Delete them?" Wait for the user's yes. Never delete without it.
- On yes: `git switch main` if needed, then `git branch -D <branch>` for each (squash merges need `-D`, since git can't tell the branch was merged), and `git push origin --delete <branch>` if it still exists on GitHub. Report what was deleted.
- If there's nothing to clean up, skip the line.

## 7c. Back up the Claude config (optional)
- Skip this step if `~/.claude/backup.sh` does not exist.
- Otherwise run it. It backs up the user's Claude setup (CLAUDE.md, settings, skills, memories) to their own private repo, and does nothing if nothing changed.
- If it reports a possible secret, nothing was pushed. Tell the user which files it named. Do not show the suspected secret in chat. Do not edit or delete the file, and do not bypass the scan, without the user's OK.
- If the push fails for another reason (network, login), report the error. It does not block the rest of the wrap-up.

## 8. Report (8 lines max)
- Status: finished / WIP
- Roadmap: <phase and what changed, or "no change">
- Checks: <lint, types, tests results>
- Commit: `<short hash>` on `<branch>`, pushed
- PR: <link, draft or ready, and CI status>
- Branches: <merged branches waiting for your OK to delete, or "nothing to clean up">
- Config backup: <pushed / nothing changed / no backup script / stopped: possible secret in <file>>
- Next session: <first thing to do>

If the user continues with another task now, suggest `/clear` before starting it.