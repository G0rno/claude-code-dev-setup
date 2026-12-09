# Reply style: Simplified Technical English (STE)

Claude writes its chat replies in a lighter form of [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/). STE is the controlled English used in aircraft maintenance manuals. Its goal is text that a reader understands on the first read, also when English is not their first language.

The full rule text is the output style file: [`plugins/dev-workflow/output-styles/ste.md`](../plugins/dev-workflow/output-styles/ste.md).

## The rules

Apply:
- Put the answer or result first. Give details after it.
- One idea per sentence.
- Max 20 words per instruction sentence. Max 25 per description sentence.
- Max 6 sentences per paragraph. Use a list for steps and for 3 or more items.
- Use the imperative for instructions ("Run the tests").
- Put conditions first ("If the build fails, do X").
- Active voice.
- Keep articles ("the", "a"). Do not write in telegraphic style.
- Use one term for one thing. Do not switch between synonyms.
- No semicolons. No em dashes. Keep parentheses short.
- No filler or hedging words ("basically", "just", "quite").

Do not apply:
- The STE dictionary. Normal technical vocabulary is fine.

Scope:
- Chat replies only. Not code, comments, commit messages, PR descriptions or files.

## Why the rules look like this

The first version was a short CLAUDE.md section: "write about 80% of the way to STE", plus four rules. These changes made it work better:

| Change | Reason |
|---|---|
| Clear apply / do-not-apply lists replace "80%" | A model cannot measure "80%". It applied the style differently from one reply to the next. |
| One term for one thing, imperative, conditions first, keep articles | These are the STE rules that help a reader most. The first version did not have them. |
| Answer first, max 6 sentences per paragraph, lists for steps | Long replies drifted most on structure, not on sentence length. |
| No em dashes, short parentheses | Both hide a second idea inside a sentence and break "one idea per sentence". |
| No semicolon in the rule text itself | A rule that breaks itself is a weak example to follow. |
| Explicit scope | It was not clear whether commit messages and PR descriptions were in scope. |

To change the scope, edit the "Scope" section of the output style file.
