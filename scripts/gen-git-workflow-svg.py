"""Generate docs/git-workflow.svg: a two-lane diagram, GitHub on the left, local computer on the right.

Edit the PHASES list, then run: python3 scripts/gen-git-workflow-svg.py
"""
import sys
from html import escape
from pathlib import Path

DEFAULT_OUT = Path(__file__).resolve().parent.parent / "docs" / "git-workflow.svg"

W = 1120
PHASE_X = 24
GH_X0, GH_X1 = 190, 490          # GitHub box column
LO_X0, LO_X1 = 790, 1090         # local box column
GH_C = (GH_X0 + GH_X1) // 2
LO_C = (LO_X0 + LO_X1) // 2
MID = (GH_X1 + LO_X0) // 2

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

C = {
    "ink": "#1f2328", "muted": "#59636e", "line": "#d1d9e0",
    "gh_fill": "#f3f0ff", "gh_stroke": "#8250df",
    "lo_fill": "#ddf4ff", "lo_stroke": "#0969da",
    "push": "#bc4c00", "pull": "#1a7f37",
    "band_a": "#f6f8fa", "band_b": "#ffffff",
}

# Each step: (lane, title, [command lines], [note lines], arrow)
# lane: "gh" or "lo". arrow: None, "push" (local -> GitHub) or "pull" (GitHub -> local), with label lines.
PHASES = [
    ("1. Start", [
        ("lo", "Check the repo", ["git status"], ["Uncommitted changes? Ask first."], None),
        ("lo", "Get the latest info from GitHub", [], ["Updates origin/main. Changes no files."], ("pull", ["git fetch"])),
        ("lo", "Update local main", ["git switch main"], [], ("pull", ["git pull"])),
        ("lo", "Create the branch", ["git switch -c feat/<name>"], ["Types: feat, fix, refactor, docs, test.", "Never work on main."], None),
    ]),
    ("2. Work", [
        ("lo", "Edit the code", [], ["Run lint, type checks and tests."], None),
        ("lo", "Stage files by name", ["git add <files>"], ["Never stage .env or secrets."], None),
        ("lo", "Commit", ['git commit -m "feat: ..."'], ["A snapshot. Only on your computer."], None),
    ]),
    ("3. Share", [
        ("gh", "Branch now on GitHub", [], ["Backed up off your computer."], ("push", ["git push -u origin feat/<name>"])),
        ("gh", "Draft pull request opens", [], ["CI runs the checks.", "A draft cannot be merged by mistake."], ("push", ["gh pr create --draft"])),
        ("gh", "PR updates, CI runs again", [], ["Repeat commit + push as often", "as needed."], ("push", ["git commit, then git push"])),
    ]),
    ("Next session\n(if the work\ncontinues)", [
        ("lo", "Resume the branch", ["git switch feat/<name>"], [], ("pull", ["git fetch", "git pull"])),
        ("lo", "Bring in new work from main", ["git merge origin/main"], ["Merge, never rebase.", "Conflicts? Stop and ask."], None),
    ]),
    ("4. Review", [
        ("gh", "PR ready for review", [], ["Title and body: what, why, tests, risks."], ("push", ["gh pr ready"])),
        ("gh", "CI green + your approval", ["gh pr checks"], ["Claude never merges without your OK."], None),
    ]),
    ("5. Merge", [
        ("gh", "Squash merge into main", [], ["One commit on main.", "Branch deleted on GitHub."], ("push", ["gh pr merge --squash", "--delete-branch"])),
        ("lo", "Local main up to date", ["git switch main"], [], ("pull", ["git pull"])),
        ("lo", "Clean up local branches", ["git branch -D feat/<name>"], ["Only merged branches.", "Always ask first."], None),
    ]),
]

TITLE_H, CMD_H, NOTE_H, PAD = 20, 18, 17, 12
ROW_GAP = 14


def box_height(cmds, notes):
    return PAD + TITLE_H + CMD_H * len(cmds) + NOTE_H * len(notes) + PAD - 4


out = []
add = out.append

y = 150
rows = []
bands = []
for phase, steps in PHASES:
    band_top = y - 10
    for lane, title, cmds, notes, arrow in steps:
        h = box_height(cmds, notes)
        if arrow:
            h = max(h, 22 + 18 * len(arrow[1]) + 20)
        rows.append((y, h, lane, title, cmds, notes, arrow))
        y += h + ROW_GAP
    bands.append((phase, band_top, y - ROW_GAP + 10))
    y += 16
legend_y = y + 10
H = legend_y + 70

add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
    f'font-family="{SANS}" role="img" aria-labelledby="t d">')
add('<title id="t">Git workflow: from a new branch to a merge into main</title>')
add('<desc id="d">Two lanes. GitHub is on the left, your computer is on the right. '
    'Time goes from top to bottom. Arrows show commands that move work between the two.</desc>')
add('<defs>'
    f'<marker id="ah-push" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{C["push"]}"/></marker>'
    f'<marker id="ah-pull" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{C["pull"]}"/></marker>'
    '</defs>')
add(f'<rect width="{W}" height="{H}" rx="12" fill="#ffffff"/>')

# Title
add(f'<text x="{W//2}" y="40" text-anchor="middle" font-size="22" font-weight="700" fill="{C["ink"]}">Git workflow: from a new branch to a merge into main</text>')
add(f'<text x="{W//2}" y="64" text-anchor="middle" font-size="13" fill="{C["muted"]}">Time goes from top to bottom. You type every command on your computer. Arrows show where the work goes.</text>')

# Phase bands
for i, (phase, top, bottom) in enumerate(bands):
    fill = C["band_a"] if i % 2 == 0 else C["band_b"]
    add(f'<rect x="12" y="{top}" width="{W-24}" height="{bottom-top}" rx="8" fill="{fill}"/>')
    for j, line in enumerate(phase.split("\n")):
        weight = "700" if j == 0 else "400"
        size = 15 if j == 0 else 12
        add(f'<text x="{PHASE_X}" y="{top + 26 + j*17}" font-size="{size}" font-weight="{weight}" fill="{C["ink"] if j == 0 else C["muted"]}">{escape(line)}</text>')

# Lane headers and lifelines
for cx, label, sub, stroke, fill in [
    (GH_C, "GitHub", "remote copy: origin", C["gh_stroke"], C["gh_fill"]),
    (LO_C, "Your computer", "local repo", C["lo_stroke"], C["lo_fill"]),
]:
    add(f'<rect x="{cx-150}" y="86" width="300" height="48" rx="10" fill="{stroke}"/>')
    add(f'<text x="{cx}" y="108" text-anchor="middle" font-size="17" font-weight="700" fill="#ffffff">{label}</text>')
    add(f'<text x="{cx}" y="125" text-anchor="middle" font-size="12" fill="#ffffff" opacity="0.9">{sub}</text>')
    add(f'<line x1="{cx}" y1="134" x2="{cx}" y2="{legend_y - 20}" stroke="{stroke}" stroke-width="3" stroke-dasharray="2 6" stroke-linecap="round" opacity="0.55"/>')

# Steps
for (y0, h, lane, title, cmds, notes, arrow) in rows:
    x0, x1 = (GH_X0, GH_X1) if lane == "gh" else (LO_X0, LO_X1)
    fill = C["gh_fill"] if lane == "gh" else C["lo_fill"]
    stroke = C["gh_stroke"] if lane == "gh" else C["lo_stroke"]
    add(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
    ty = y0 + PAD + 14
    add(f'<text x="{x0+14}" y="{ty}" font-size="14" font-weight="700" fill="{C["ink"]}">{escape(title)}</text>')
    ty += TITLE_H
    for cmd in cmds:
        add(f'<text x="{x0+14}" y="{ty}" font-family="{MONO}" font-size="12.5" fill="{stroke}">{escape(cmd)}</text>')
        ty += CMD_H
    for note in notes:
        add(f'<text x="{x0+14}" y="{ty}" font-size="12" fill="{C["muted"]}">{escape(note)}</text>')
        ty += NOTE_H

    if arrow:
        kind, labels = arrow
        color = C[kind]
        ay = y0 + h // 2 + 10
        if kind == "push":   # local lifeline -> GitHub box
            xa, xb = LO_C, GH_X1 + 2
        else:                # GitHub lifeline -> local box
            xa, xb = GH_C, LO_X0 - 2
        # start at the lifeline, but draw behind boxes of the other lane
        add(f'<line x1="{xa}" y1="{ay}" x2="{xb}" y2="{ay}" stroke="{color}" stroke-width="2.5" marker-end="url(#ah-{kind})"/>')
        add(f'<circle cx="{xa}" cy="{ay}" r="5" fill="{color}"/>')
        n = len(labels)
        for k, lab in enumerate(labels):
            ly = ay - 10 - (n - 1 - k) * 17
            tw = len(lab) * 7.6 + 14
            add(f'<rect x="{MID - tw/2}" y="{ly - 13}" width="{tw}" height="17" rx="4" fill="#ffffff" opacity="0.92"/>')
            add(f'<text x="{MID}" y="{ly}" text-anchor="middle" font-family="{MONO}" font-size="12.5" font-weight="600" fill="{color}">{escape(lab)}</text>')

# Legend
lx = 190
add(f'<line x1="{lx+50}" y1="{legend_y+20}" x2="{lx}" y2="{legend_y+20}" stroke="{C["push"]}" stroke-width="2.5" marker-end="url(#ah-push)"/>')
add(f'<text x="{lx+62}" y="{legend_y+24}" font-size="13" fill="{C["ink"]}">Sends work to GitHub (push, gh)</text>')
lx2 = 560
add(f'<line x1="{lx2}" y1="{legend_y+20}" x2="{lx2+50}" y2="{legend_y+20}" stroke="{C["pull"]}" stroke-width="2.5" marker-end="url(#ah-pull)"/>')
add(f'<text x="{lx2+62}" y="{legend_y+24}" font-size="13" fill="{C["ink"]}">Gets work from GitHub (fetch, pull)</text>')
add(f'<text x="{W//2}" y="{legend_y+50}" text-anchor="middle" font-size="12" fill="{C["muted"]}">A box with no arrow happens only in its own lane.</text>')

add('</svg>')
target = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT
target.write_text("\n".join(out) + "\n")
print(f"wrote {target} ({W}x{H})")
