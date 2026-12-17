# Report format

Zero Clutter answers in a shape people scan in seconds, and writes the same
findings as a file machines parse. It borrows from two standards:

- **[Conventional Comments](https://conventionalcomments.org/):** every
  finding has a kind (issue, question, suggestion) and how much it matters
  (blocking, major, minor).
- **[SARIF 2.1.0](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html):**
  every finding has a rule ID, a level, a location and a fix, so CI and code
  hosts can read it.

## The chat answer

Always Markdown tables, in this order: the verdict, the copy read (whenever
copy is on screen), the findings (omit when empty), then Keep and Next. No
framed block and no bulleted findings.
Every Kind, Severity, Verdict, Keep, Next and count cell carries its scan
emoji (below). SARIF and machine fields stay plain text with no emoji.

| Gate | Subject | Verdict | Blocking | Major | Minor | Pending | Passed | N/A |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| design (G2) | Onboarding Option 3 | ❌ FAIL | 🔴 2 | 🟠 1 | 🟡 1 | ⏳ 2 | ✅ 7/13 | ➖ 2 |

| # | Kind | ID | Principle | Severity | What's wrong | Where | Fix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 🔧 Fix | CONS-07 | Consistency | 🔴 blocking | "3%" hard-coded in 6 places | `pitch_v3.dart:46` +5 | One APY constant, used everywhere |
| 2 | 🔧 Fix | HIER-11 | Hierarchy | 🟠 major | Caption under the amount is smaller than the body | story 3 › statement | Use the body size |
| 3 | 🤔 Decide | PROC-07 | Process | 🔴 blocking | Frames have 8 screens; we show 5 | | Keep 5? (recommend: yes) |
| 4 | 🤔 Decide | WORD-05 | Words | 🟡 minor | "upto" in the frames' copy | | Change to "up to"? (recommend: yes) |
| | ⏳ Check | SENSE-02 | Senses | ⏳ pending | haptics and feel | | on a device |
| | ⏳ Check | ZCL-01 | Zero Cognitive Load | ⏳ pending | first-run screens | | first-use test with a person (G5) |

| | |
| --- | --- |
| ✅ Keep | one statement per screen · sharp vector glyphs · a colour per guarantee |
| 👉 Next | One APY constant and body-size type on story 3, then send 3 and 4 to the approver |

### Copy read (HR-16)

Whenever copy is on screen, the second table says how a first-time user reads
it. Quote each line that carries meaning exactly. Read it with only what's on
that screen. Tag each line `😕 Confusing` (it leaves open something that
matters to the user) or `🙂 Clear` (nothing that matters left open; `❓ Left
open` is `—`). Read each line with the rest of the screen: a line that
answers another line's question is Clear; whether a promise holds is a
`⏳ Check`, not a confusion. Each Confusing line's open question becomes a numbered `🤔 Decide`
row with at most two options, both full lines marked `(new, needs approval)`.
A promise an option makes becomes a `⏳ Check` row. Example (`copy` mode):

| Gate | Subject | Verdict | Blocking | Major | Minor | Pending | Passed | N/A |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| copy (G2) | Physical card › add money | 🟡 OPEN | 🔴 0 | 🟠 1 | 🟡 0 | ⏳ 1 | ➖ — | ➖ — |

| 📖 Copy | 🎯 Verdict | 👀 User reads it as | ✅ Clear | ❓ Left open |
| --- | --- | --- | --- | --- |
| "Add $100 to get your free physical card" | 😕 Confusing | "Pay $100 and get a card", which fights "free" | $100 gets a physical card · the card costs nothing | Fee or deposit? · where does the $100 go? · one-time? · why $100? |
| "From" · "Debit card number" | 😕 Confusing | The $100 is charged to my debit card | The money comes from a debit card | Same as above: a charge or a top-up? |
| "Add $100" | 🙂 Clear | Tapping this moves $100 | The action and the amount | — |

| # | Kind | ID | Principle | Severity | What's wrong | Where | Fix |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 🤔 Decide | WORD-02 | Words | 🟠 major | A new user can read the $100 as the card's price | card › title | A: keep the title, add "It goes into your Ryze balance. Spend or withdraw it anytime." · B: "Get your free physical card" over "Add $100 to your balance to unlock it. The money stays yours." (new, needs approval) (recommend: A, keeps the Figma title) |
| | ⏳ Check | HR-16 | House rule | ⏳ pending | "Withdraw it anytime" is only true if the $100 isn't locked until the card arrives | 1A | product confirms before it ships |

| | |
| --- | --- |
| ✅ Keep | "Add $100" names the action · one field, one job |
| 👉 Next | Pick A or B; product confirms the $100 isn't locked |

### Push notifications (HR-39)

When the copy is push notifications, whether the PM asks to generate,
review, gate or rewrite them, the push table replaces the copy read table.
One row per push, laid out the way iOS shows it: a bold title on one line
and a regular body of up to 4 lines. The icon and time come from iOS and are
not copy, and the subtitle stays out until Ryze uses one. `Now` quotes the
current push as `Title / Body`, or `—` when generating. `📌 Title` and
`📝 Body` are the HR-39 headline version; Trim A and Trim B are shorter
bodies, `—` when there is nothing left to cut. Every new line is `(new,
needs approval)`, said once under the table rather than in each cell. A
title that won't fit one line on the smallest iPhone (about 30
characters), or a body past 4 lines, is a `🔧 Fix` row. A trim that hides a
fee or a cap, or turns an estimate into a promise, is a `⏳ Check` row.

| # | 📲 Case | Now | 📌 Title | 📝 Body | 🔽 Trim A | 🔽 Trim B | 📉 Drops | 👉 Pick |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Pending, instant offer | Venmo / $480 from Venmo arrives Dec 16. Get it today for $7.20 | Venmo | $480 arrives Dec 16 · Today for $7.20 fee | $480 arrives Dec 16 · Get it now | $480 arrives Dec 16 | A: fee amount · B: the offer | A, if legal clears the fee showing on tap |
| 2 | Paid early, split | Acme Corp / $10,000 from Acme Corp is here. Paid early. $2,500 more on Dec 16 | Acme Corp | $10,000 paid early · Rest on Dec 16 | — | — | — | Body: the rest is never trimmed (HR-39) |
| 3 | Returned | Check deposit / Your check was returned. $240.00 was reversed from your account. | Check deposit | $240 removed · Check returned | $240 check returned | $240 removed | A: that the money left · B: why | Body: "removed" alone hides why, "returned" alone hides that it's gone |

All titles, bodies and trims are (new, needs approval); the PM picks.

After the table, offer the lock screen mock: the picks rendered as iOS
pushes, title bold on one line, body up to 4 lines.

### Scan emoji

Use these exact symbols (colour by default; never ones that need U+FE0F).

| Slot | Emoji | Values |
| --- | --- | --- |
| Verdict | ✅ ❌ 🟢 🟡 | `✅ PASS` · `❌ FAIL` · `🟢 READY` · `🟡 OPEN` |
| Counts | 🔴 🟠 🟡 ⏳ ✅ ➖ | `🔴 <n>` blocking · `🟠 <n>` major · `🟡 <n>` minor · `⏳ <n>` pending · `✅ <passed>/<checked>` · `➖ <n>` N/A (spec Passed/N/A use `➖ —`) |
| Kind | 🔧 🤔 💡 ⏳ | `🔧 Fix` · `🤔 Decide` · `💡 Suggest` · `⏳ Check` |
| Severity | 🔴 🟠 🟡 ⏳ | `🔴 blocking` · `🟠 major` · `🟡 minor` · `⏳ pending` |
| Keep / Next | ✅ 👉 | `✅ Keep` · `👉 Next` |
| Copy read headers | 📖 🎯 👀 ✅ ❓ | `📖 Copy` · `🎯 Verdict` · `👀 User reads it as` · `✅ Clear` · `❓ Left open` |
| Copy verdict | 😕 🙂 | `😕 Confusing` · `🙂 Clear` |
| Push headers | 📲 📌 📝 🔽 📉 👉 | `📲 Case` · `📌 Title` · `📝 Body` · `🔽 Trim A` · `🔽 Trim B` · `📉 Drops` · `👉 Pick` |

### Kinds

| Kind | Holds | Label (SARIF `properties.label`) |
| --- | --- | --- |
| 🔧 Fix | Problems the team fixes | `issue` |
| 🤔 Decide | Spec conflicts, taste calls, missing facts: the approver decides | `question` |
| 💡 Suggest | Optional improvements nobody asked for | `suggestion` |
| ⏳ Check | Still pending: a device, a person, a capture | `pending` |
| ✅ Keep | What works (1 to 3 things), in the last table | `keep` |

Fix, Decide and Suggest rows are numbered down the `#` column. Check rows
leave `#` empty. Where is `file:line`, `screen › element` or `R#` for a spec
row. Escape a literal `|` in a cell as `\|`.

### Principle names

| ID prefix | Name |
| --- | --- |
| ZCL | Zero Cognitive Load |
| CLUT | Clutter |
| WORD | Words |
| DEF | Defaults |
| PROG | One context |
| HIER | Hierarchy |
| FB | Feedback |
| CONS | Consistency |
| MENT | Familiar |
| CHOICE | Choices |
| SENSE | Senses |
| UNIQ | Unique design |
| SCI | Science of delight |
| SURF | Surfaces |
| WEB | Web |
| PROC | Process |
| HR | House rule |
| P | Project rule |

## The SARIF file

Written to `.zero-clutter/reports/<date>-<name>.sarif` in pr mode, or when
asked. One run, one tool, one result per finding and per pass. Minimal shape:

```json
{
  "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
  "version": "2.1.0",
  "runs": [{
    "tool": { "driver": {
      "name": "zero-clutter",
      "version": "0.5.0",
      "informationUri": "https://github.com/prithvi-zeta/zero-clutter",
      "rules": [{
        "id": "HIER-11",
        "name": "Hierarchy",
        "shortDescription": { "text": "Every text run is at or above the small-type floor, except the terms and conditions" },
        "defaultConfiguration": { "level": "warning" }
      }]
    }},
    "properties": { "mode": "design", "gate": "G2", "verdict": "FAIL", "subject": "Onboarding Option 3" },
    "results": [{
      "ruleId": "HIER-11",
      "kind": "fail",
      "level": "warning",
      "message": { "text": "Caption under the amount is smaller than the body. Fix: use the body size." },
      "locations": [{
        "physicalLocation": { "artifactLocation": { "uri": "lib/features/onboarding_app/widgets/pitch_v3.dart" }, "region": { "startLine": 120 } },
        "logicalLocations": [{ "name": "story 3 › statement" }]
      }],
      "properties": { "label": "issue", "severity": "major" }
    }]
  }]
}
```

### Mapping

| Kind · severity | SARIF `kind` | SARIF `level` |
| --- | --- | --- |
| Fix · blocking | `fail` | `error` |
| Fix · major | `fail` | `warning` |
| Fix · minor | `fail` | `note` |
| Decide | `review` | from severity, as above |
| Suggest | `informational` | `note` |
| Check | `open` | `none` |
| a passed check | `pass` | `none` |
| n/a | `notApplicable` | `none` |

- `properties.label` (`issue`, `question`, `suggestion`, `pending`) and
  `properties.severity` keep the chat meaning.
- `message.text` is `<what>. Fix: <fix>` for issues and suggestions,
  `<what>. Ask: <question> (recommend: <x>)` for questions, and
  `<what>. Next: <step>` for pending. Add SARIF `fixes` only for an exact text change.
- A UI finding without a file uses `logicalLocations` only.
- The CI gate (`scripts/gate.py`) fails the build on any `error` with kind
  `fail` or `review`, and prints the same tables (with scan emoji).
