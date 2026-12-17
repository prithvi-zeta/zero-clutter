# Changelog

Versions of the Zero Clutter system. Each skill also keeps its own changelog.

## 0.8.0 — 2026-12-14

- **Two new house rules** from Bhavin's Withdraw redesign review, 13 Dec
  2026 (F-055 to F-064):
  - HR-37: controls the user taps to decide sit within thumb reach, in the
    middle or lower part of the screen, not the top.
  - HR-38: a static line beats one built from live values ("$5,791.62
    still earning…"), which reads oddly at $0 or $1.
- **Sharpened:** HR-07 (no large empty band between the hero and the
  controls), HR-16 (every set of copy options includes one with
  personality, like "$56 on its way to SoFi"; a supporting line sits with
  the action it argues for), HR-21 (show the "none" and "only one" states
  before the full list), HR-26 (no hyphen as a separator in buttons,
  titles or headings), HR-30 (the secondary button names its good
  outcome, "Keep in Ryze", not "Cancel").
- F-063 and F-064 (Change always opens the sheet; redesign the sheet) are
  logged as design tasks for the flow, with no shared rule.
- **One more rule** from Bhavin's Teams call, 14 Dec 2026 (F-065):
  - HR-39: push notifications read like headlines. The title is the
    sender ("Acme Corp"); the body leads with the amount, then what
    happened, then at most one detail ("$10,000 paid early · Rest on Dec
    16"). No you, your, from or full sentences. Reviews show a push table
    (title, body, two shorter trims, what each drops) and the PM picks.
  - Email, also in his note, is still open.

## 0.7.0 — 2026-12-07

- **Five new house rules** from Bhavin's CPD prio check-in, 27 Nov 2026
  (F-046 to F-054):
  - HR-32: the screen after a submit says the step is done before any
    pitch. Flagged in his words: it "feels like an ad that's randomly
    thrown in the middle".
  - HR-33: the word the user acts on is highlighted; no block of
    same-colour text.
  - HR-34: no word hangs alone on a last line; no headline past three lines.
  - HR-35: rare, costly flows are pushed back as "don't build for MVP"
    (under about 10% with a workaround). Also step 6a in spec mode.
  - HR-36: the confirm step for money that can't come back says so, for
    a new recipient only.
- **Sharpened:** HR-06 (split crowded spec copy across screens, never drop
  a line), HR-26 (lowercase after a comma), HR-29 (long or multi-step
  waits list their steps, spinner then tick), HR-30 (shortest CTA, "Link
  Dustin's bank account to claim"). HR-27 now also cites F-050.

## 0.6.2 — 2026-12-03

- **Redaction check covers Indian IDs.** It now also fails on Aadhaar
  numbers (12 digits, spaced or not, that pass the Verhoeff check, so most
  look-alike numbers aren't flagged) and PANs (five letters, four digits
  and a letter, with a valid holder-type letter). RISK.md and the allowlist list the new types.
- The redaction check and its allowlist are owned by Prithvi Ravi, not
  Rishi as 0.6.1 said.

## 0.6.1 — 2026-12-03

- **Risk and who decides.** New team note, [RISK.md](RISK.md), linked from
  the README: what risk we accept when an agent reviews design and copy,
  and what always stays with a person (final copy, anything legal or
  financial on screen, the call on a blocking finding, merges and
  releases, first-use tests). Customer data, customer names and secrets
  never go into a prompt.
- SKILL.md now says the same: a person makes those calls, a blocker is
  never waived, and real customer data or a secret in what was shared is
  not quoted but raised as a Check row.
- **Redaction check.** `scripts/check.py` now fails when any tracked file
  holds a secret (API keys and tokens, private keys, Teams, Slack and
  Discord webhooks, `password=`) or customer data (emails, phone numbers,
  Luhn-valid card numbers, SSNs, long account numbers). Findings show file,
  line and type with the value masked. Test data is allowed by
  `scripts/redaction-allowlist.txt` (each entry with a reason) or by
  `redaction: allow <reason>` on the line. Tests in
  `scripts/test_redaction.py` run in CI. Owner: Rishi.

## 0.6.0 — 2026-11-26

- **Design feedback from the 23 Nov run-through.** Every run asks four
  questions of each element: can it go, can it be better, what's
  unintuitive, how will the user read it. Flows with more than one screen
  are now walked as the user: each CTA leads to what it promised (HR-18),
  and the flow keeps its story (HR-31). Six new house rules: copy is
  punctuated (HR-26), one theme and one art style (HR-27), a pick sits in
  its own labelled, card-like section (HR-28), every server wait is
  designed (HR-29), the button says what happens next (HR-30), and a flow
  keeps its story (HR-31).
- **Sharpened:** HR-01 (linked docs and comments in the mock file are
  sources), HR-04 (a better wording goes to the approver as a question),
  HR-07 (gaps look even by eye, not only by measurement), HR-09 (text is
  there from the first frame, one thing moves), HR-17 and HR-18. ZCL-04,
  WORD-02, FB-03 and CONS-01 now say so too. HR-28 is for a pick under
  pitch copy; screens that are only the pick keep F-002's no-labels rule.
- **Log entries F-025 to F-045**, including the product and engineering
  points from the meeting, which carry no design rule.
- New design fixture: the receive money flow.

## 0.5.0 — 2026-11-26

- **Design feedback from the 12 Nov run-through.** Every run now goes
  element by element: can it go, can it be better. Eight new house rules:
  icons and taps mean what they say (HR-18), a lone action is a bright
  primary (HR-19), phone and account numbers read at a glance (HR-20),
  every combination of what the user has is designed (HR-21), errors wait
  until the user leaves the field (HR-22), fields fill what they can
  (HR-23), gestures don't fight scrolling, checked only when the screen has
  one (HR-24), and lists and endings work as people expect (HR-25).
- **Sharpened:** HR-17 (art of an object carries no number, eye or copy),
  HR-07 (the same gap across screens next to each other, chevrons centred
  on their text), HR-02 (art and animation come with options), HR-16 (rates
  get a legal check, a list's name fits everything it will hold). CLUT-01,
  ZCL-04, PROC-04, FB-04 and DEF-02 now say so too. Log entries F-006 to F-024.
- **One skill.** Delight Police is folded into design mode
  (`references/design-check.md`, with its fixtures in `design-examples.md`)
  and removed; every check it ran still runs. The installer clears old
  Delight Police installs. README updated.

## 0.4.10 — 2026-11-12

- **Any repeat is a finding (HR-17).** A phrase or value shown twice on one
  screen is flagged wherever it sits, text or control, tappable or not, and
  whether or not the screen was approved before. WORD-04 now covers values
  and controls, CLUT-01 runs the removal test on every element, CLUT-05
  names the two-controls case, and every run sweeps for repeats before the
  Keep row. Only the commit button may restate the amount it commits. Log
  entry D-017.

## 0.4.9 — 2026-11-11

- **Copy read verdict.** Every line in the copy read table now carries a
  `🎯 Verdict`: `😕 Confusing` when it leaves open something that matters
  to the user, or `🙂 Clear` when it doesn't. Every Confusing line gets a
  Decide row; a Clear line's Left open is `—`. Each line is read with the
  rest of the screen: a line that answers another line's question is Clear,
  and whether a promise is true is a Check, not a confusion. HR-16 updated.

## 0.4.8 — 2026-11-05

- **Read the copy as the user (HR-16).** Whenever copy is on screen, in any
  mode, the answer adds a copy read table: each line that carries meaning,
  how a first-time user reads it, what's clear and what's left open. Each
  open question becomes a Decide row with at most two copy options marked
  `(new, needs approval)` and a pick. Promises in an option become Check
  rows for product. New `copy` mode for "what will the user understand from
  this". Log entry D-016.

## 0.4.7 — 2026-10-29

- **Contrast is not checked.** Removed the measured-contrast item and the
  contrast-rank item. Reviews measure padding, size, timing and asset
  resolution, and do not flag contrast. 133 checklist items.

## 0.4.6 — 2026-10-29

- **Scan emoji in every chat table.** Kind, Severity, Verdict, Keep, Next and
  the count cells always carry their emoji (🔧 Fix, 🤔 Decide, 💡 Suggest,
  ⏳ Check, 🔴/🟠/🟡 severity, ✅ PASS / ❌ FAIL / 🟢 READY / 🟡 OPEN,
  ✅ Keep, 👉 Next). SARIF stays plain. `gate.py` prints the same emoji
  tables. See `references/report-format.md`.

## 0.4.5 — 2026-10-29

- **Small type is judged from the screenshot.** A still, mock or Figma frame
  is enough for HIER-11. Compare each text run to the body on that screen
  and flag every smaller step. Lack of a font token does not make it pending.
  The only exception is the terms and conditions.

## 0.4.4 — 2026-10-29

- **No small type except the terms.** Text under the floor (14pt on iOS,
  14sp on Android, 14px on web and Flutter), and any caption, footnote or
  extra-small style, is flagged. The only exception is the terms and
  conditions. See HIER-11 and HR-15.

## 0.4.3 — 2026-10-29

- **Answers are tables.** The chat verdict, every finding, Keep and Next, and
  the feedback-mode entry are Markdown tables. The CI gate prints the same
  tables. See `references/report-format.md`.

## 0.4.2 — 2026-10-29

- **Every symbol renders as colour emoji.** The fix line now uses 🎯 (was a
  pencil) and the question line ❓ (was a speech bubble). Both old symbols showed
  as small black glyphs in GitHub's code blocks. `scripts/check.py` now fails on
  any emoji that needs a variation selector to show in colour.

## 0.4.1 — 2026-10-29

- **One framed block.** The answer is a `text` code block with a left border
  (`╭─ ├─ │ ╰─`) and a labelled divider per section, so it looks the same in
  every terminal, IDE, chat and on GitHub, and keeps its alignment.
- **Easy to scan.** An emoji per section (🔧 Fix, 🤔 Decide, 💡 Suggest, ⏳ Check,
  ✅ Keep, 👉 Next), a severity dot on every finding and on the totals
  (🔴 blocking, 🟠 major, 🟡 minor), and a verdict badge (✅ PASS, ❌ FAIL,
  🟢 READY, 🟡 OPEN).
- **Findings numbered per section** (F1, D1, S1): 📍 what's wrong, the where
  under it, 🎯 the fix (❓ the question in Decide). Lines wrap at about 90
  characters.
- `gate.py` prints the same frame.

## 0.4.0 — 2026-10-29

- **Runs on anything with a UI.** New `references/platforms.md`: how to find
  the platform (native iOS, native Android, Flutter, web app, website) and
  collect evidence on each (screenshots, smallest size, large text, motion,
  contrast, speed), plus the checks that change by platform (safe areas and
  haptics on phones, keyboard and focus on the web, Web Vitals on websites).
- **Clean, grouped answer.** A verdict line, then **Fix**, **Decide**,
  **Suggest**, **Check**, **Keep** and **Next**. Findings are numbered and
  take three short lines each: ID, principle and severity; what and where;
  the fix. Markdown, so it renders well in Claude Code, Cursor and chat.
  Follows Conventional Comments; see `references/report-format.md`.
- **SARIF reports.** pr mode writes `.zero-clutter/reports/<date>-<name>.sarif`
  next to the Markdown report; other modes on request.
- **CI gate.** `skills/zero-clutter/scripts/gate.py` reads the reports,
  prints the same grouped summary, annotates the PR and fails on blocking
  findings. Example workflow: `examples/ci/zero-clutter-gate.yml`. Sample
  report: `examples/reports/onboarding-option-3.sarif`.
- Result words unified across the mode guides (`pass`, `issue`, `question`,
  `pending`, `n/a`).

## 0.3.0 — 2026-10-29

- **One command, any tool.** Zero Clutter is now a single `zero-clutter` skill
  that picks the gate from what you give it (spec, design, change, PR,
  first-use, feedback) and answers in a few lines: `✗` findings with the fix,
  `?` questions for the approver, passes as a count.
- **Plugins:** Claude Code plugin and marketplace (`.claude-plugin/`), Cursor
  plugin (`.cursor-plugin/`, with a command and a rule), Gemini CLI extension.
  The installer covers Codex, Copilot and manual installs.
- **Generic, project-aware.** Reads the project's `AGENTS.md`, README and
  `.zero-clutter/adapter.md` first. Each repo keeps its own house rules and
  feedback log in `.zero-clutter/`; `zero-clutter setup` creates them. The
  approver is Bhavin unless the project names someone else.
- **Reviewer agent** (`agents/zero-clutter-reviewer.md`) runs the full PR
  review in its own context.
- The gate skills from 0.2.0 became the skill's mode guides in
  `skills/zero-clutter/references/`. Delight Police moved to
  `skills/delight-police/`, unchanged. RyzeDesign's log is now a worked
  example in `examples/ryzedesign/`.
- `scripts/check.py` also checks every relative link and that all manifests
  share one name and version.

## 0.2.0 — 2026-10-29

- Zero Clutter becomes the quality system for every project, not just a
  collection of skills.
- `principles/`: Bhavin's *Design for Delight Principles* and *The Science
  behind Delight*, word for word, as the one source of truth.
- `checklist/`: the 15-question checklist for people, and 134 portable items
  with stable IDs (from RyzeDesign's checklist, with stack-specific verify
  steps moved to project adapters).
- `gates/`: six gates, G1 spec to G6 release, with owners and exit criteria.
- `feedback-log/`: log of review feedback (19 entries seeded from RyzeDesign)
  and 14 house rules learned from it; zero-escape policy.
- `skills/`: spec-check (G1), build-gate (G3, G4), first-use (G5),
  feedback-intake (the loop). Delight Police (G1, G2) unchanged.
- `templates/`: PR template, review report, ticket checklist, first-use test,
  project adapter.
- `scripts/install.py`: installs every skill for Claude Code, Cursor, Codex and
  Copilot, and adopts a repo with `--project`. `scripts/check.py` and a CI
  workflow keep principles, IDs, rules and log entries consistent.

## 0.1.1 — 2026-10-28

- Delight Police skill (see `delight-police/CHANGELOG.md`).
