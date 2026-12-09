## How to reply to me
The reply style is the STE output style from the dev-workflow plugin (`dev-workflow:STE`).
Select it as the default output style. See docs/reply-style.md in the claude-code-dev-setup repo.

## Default development rules (all code projects)
A project's own CLAUDE.md can override any of these; its rule wins.
- Never commit code to main. One branch + pull request per change. Merging waits for my approval.
- Markdown-only changes (every changed file is `.md`) can go straight to main, no branch or PR.
- Run the project's lint, type checks and tests before every commit, and show the output.
- Every bug fix includes a regression test.
- Never weaken, skip or delete a test to make it pass without asking.
- Ask before adding a dependency, and say why.
- Ask before destructive commands (reset --hard, push --force, branch -D, deleting files).
- Never use `git commit --no-verify`.
- Never write secrets in code or commit `.env`. Use environment variables.
- If a repo has no CLAUDE.md, say so once and offer to create a short one (purpose, install, test, lint commands).
