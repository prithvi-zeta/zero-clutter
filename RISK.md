# Risk and who decides

What we let an agent do when we use Zero Clutter for design and copy review, and what always stays with a person. It's for everyone who runs it: designers, PMs and engineers.

Owner: Prithvi Ravi. Change it by PR, like anything else here.

## What we accept

An agent is a fast first reviewer, not the last one. We accept that:

- **It misses things.** A ✅ PASS means it found nothing, not that nothing is wrong. Contrast, haptics, sound, speed and taste are outside what it can judge.
- **It flags things that aren't problems.** Push back on a finding you think is wrong. Note why in the PR, or log it so the rule gets sharper.
- **It drafts.** Copy options, house rules, log entries, plans and reports are drafts. Copy it proposes is marked `(new, needs approval)` and goes nowhere until someone picks it.
- **It reads what we give it.** Specs, mocks, screenshots, Figma frames and code. So we're careful about what that is (below).

## What stays with a person

| Work | Who | Why |
| --- | --- | --- |
| Final copy on screen | The approver | The agent gives options and a pick. It never changes the copy in the work itself |
| Anything legal or financial on screen: rates, APY, fees, limits, terms | Legal or product confirms | A wrong number or promise is a real cost to a real user |
| The call on a 🔴 Blocking finding | The approver, with the author | Fix it, or overrule it and write down why. The agent never waives one |
| Merges to main | One person approves the PR | A green CI gate is not an approval |
| Releases | The maintainer | A version bump on main posts to the team's Teams channel |
| First-use tests on new flows | A real person who hasn't seen the work | An agent pass alone stays ⏳ pending |
| Changes to screens already handed off | Whoever asked for them | Frozen screens only change on request (HR-14) |
| Demos and videos sent to the approver | The person sending | Watch it end to end first (HR-13) |
| The principles' wording | Nobody edits it | Bhavin owns it |

## What never goes into a prompt

- **Customer data.** Real names, phone or account numbers, balances, emails, or screenshots from a live account. Use mocks and test data. If a screenshot has real data, blur it or don't share it.
- **Customer names.** Call it "the client" or use the project's code name.
- **Secrets.** Tokens, keys, passwords, webhook URLs. Not in a prompt, not in a log entry, not in a commit.

**CI blocks these.** Every PR and push to main runs a redaction check over every file in the repo. It fails on API keys and tokens, private keys, Teams, Slack and Discord webhooks, `password=` values, emails, phone numbers, card numbers, SSNs, Aadhaar numbers, PANs and long account numbers. It shows the file, line and type, never the full value.

**If it flags test data:**

- Use test data it already allows: `@example.com` emails, 555-0100 to 555-0199 phone numbers, published test cards like 4242 4242 4242 4242, and placeholders like `<token>`.
- Or add `redaction: allow <why>` to the end of that line. The reason is required.
- Or add an entry to [the allowlist](scripts/redaction-allowlist.txt), with a reason.

If it flags real data, remove it. If it was a secret, rotate it too: it's in the git history.

Changes to the patterns ([redaction.py](scripts/redaction.py)) or the allowlist go through a PR, like any other rule. Owner of the redaction check: Prithvi Ravi.

## When something goes wrong

If the agent let something through, or a rule here didn't hold, say `zero-clutter` with the feedback. It logs it and proposes a rule. A person reviews that rule in the PR before it counts.
