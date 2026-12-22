# Test the checklist with five builders before adding content

Ask five robot builders to finish one card each while you watch. The release works if four
finish within 10 minutes without help and can say what the card protects against.

## The test answers four questions

1. Can the builder pick a moment from the home page?
2. Can they finish one card without help?
3. Can they say what the card protects against?
4. Which card would they skip, and why?

## Prepare a session without risk

Use the site or `mkdocs serve`. Never ask for passwords, account names, vulnerabilities or
personal incidents.

Let a command card run only on the tester's own machine or a spare robot. Keep motors
disconnected, or lift the wheels off the ground.

## Run one builder in 20 minutes

| Time | Activity | Facilitator prompt |
|---|---|---|
| 0–2 min | Explain purpose and privacy | “We are testing the page, not you.” |
| 2–4 min | Pick a moment | “Which of these are you in this week?” |
| 4–14 min | Finish one card | “Think aloud. Tick it only if the check passes.” |
| 14–17 min | Explain it back | “What could have happened without this?” |
| 17–20 min | Collect feedback | “Which card would you skip?” |

## Record evidence without personal data

Copy this template for each tester. Use a code such as `P1`, never a name.

```text
Code:
Builds robots since:            Robot computer: Pi / Jetson / other / none
Moment picked:
Card:
Minutes to finish:              Needed help? yes / no
Check passed? yes / no / skipped
Could say what it protects against? yes / partly / no
Card they would skip, and why:
Exact phrase to fix:
```

## Turn findings into changes

Fix the cards that several testers stalled on first. Put the measured minutes on each card.

Keep the number of testers beside the findings. Five sessions show whether the page is usable,
not whether the advice fits every robot.

## Reader validation remains pending

No reader session is recorded yet. The command tests in containers do not replace watching a
builder.

**Last reviewed:** 2026-12-21
