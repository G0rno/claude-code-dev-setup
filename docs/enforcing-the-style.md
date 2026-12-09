# Enforcing the reply style

A rule in CLAUDE.md is the weakest way to set a style. CLAUDE.md is only context: its effect fades in long sessions and after compaction. This setup uses two stronger tools.

## 1. Output style (used)

- An output style is a Markdown file. Its text goes into the **system prompt**, not into the context.
- The system prompt has more weight than context, and compaction does not remove it.
- `keep-coding-instructions: true` in its frontmatter keeps Claude Code's normal coding behavior.
- The plugin ships it as `dev-workflow:STE`. Select it with `"outputStyle": "dev-workflow:STE"` in `~/.claude/settings.json`, or in the output style picker.
- The style does not use `force-for-plugin`, so you can still select another style.

## 2. UserPromptSubmit hook (used)

- The hook runs each time you send a message.
- Its output is added to the turn as context: a one-line STE reminder.
- It stops the style from drifting in long sessions. It costs a few tokens per turn.
- File: [`plugins/dev-workflow/hooks/hooks.json`](../plugins/dev-workflow/hooks/hooks.json) and [`scripts/ste-reminder.sh`](../plugins/dev-workflow/scripts/ste-reminder.sh).
- To turn it off, disable the plugin or delete the hook from `hooks.json` in your copy.

## 3. Stop hook checker (not used)

A Stop hook could read Claude's last message from the transcript and check the measurable rules: sentence length, semicolons, em dashes, paragraph length. If a rule fails, the hook blocks the stop, and Claude writes a corrected reply.

It is not in this setup because of its limits:
- You already saw the first reply. The correction comes after it, so you get more text, not cleaner text.
- It cannot check meaning rules, such as "answer first" or "one term for one thing".
- Code blocks and tables give false alarms unless the script skips them.

It can still be useful as a test for a few days, to measure how often the style breaks.

## Why not a skill or memory?

- A skill loads only when it is called, so it cannot apply to every reply.
- Memory is context, like CLAUDE.md, and has the same weakness.
