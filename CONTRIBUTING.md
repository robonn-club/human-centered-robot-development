# Contribute to Human-centered robot development

Contributions should help robot builders secure their systems, protect the data their robots record, and respect the people their robots affect. Start with a clear reader need, then connect guidance to primary sources and safe steps.

## Choose a contribution

- Correct a broken link, unclear step, or inaccurate scope statement.
- Improve a guide with a source or a tested step. Add a new page only when a reader test or a builder asks for one.
- Reproduce a lab and record its platform, release, expected result, and limits.
- Improve accessibility or navigation.

## Keep every card short and checkable

Cards live in [docs/security/](docs/security/shared-wifi.md), [docs/privacy/](docs/privacy/planning.md)
and [docs/ethics/](docs/ethics/studies.md). Add one only when a builder has asked for it and you
can name the moment it belongs to.

Each page opens with a short title, then its point on one line marked `{ .subtitle }`. Short
titles fit on two lines of a phone screen.

Each card has a heading with a fixed id, a tick box, **Why**, **Do**, **Check**, **Sources**,
**More**, and **Tested on** or **Not tested**. `tools/check_guide_metadata.py` fails without them.

Privacy and ethics cards cite the law by article and link its official text. Each of their pages
ends with "This is not legal advice", and the check fails without it.

Never call a setting a protection until you have seen it block something. Test that it works
without the setting, too.

## Prepare content for review

Name the intended reader, likely harm, supported platform, and source for each technical recommendation. For personal advice, such as phones or routers, link the official source instead of copying it.

Never include credentials, personal information, private sensor data, or undisclosed vulnerabilities. Use demo systems or simulation for lab examples. Keep actuators disconnected unless an authorized safety plan governs the work.

Mark commands as tested only after reproducing them in the named environment. Record failures and untested configurations beside the instructions.

## Open an issue or pull request

Describe the reader problem and the proposed change. Link authoritative sources and include the platform and release when guidance depends on them.

Use the repository's commit prefixes: `Add`, `Update`, `Fix`, `Remove`, `Docs`, `Refactor`, `Test`, or `Build`. Write concise English after the prefix, unless a guide serves readers in another language.

Read the [Code of Conduct](CODE_OF_CONDUCT.md) and [Security Policy](SECURITY.md) before contributing.
