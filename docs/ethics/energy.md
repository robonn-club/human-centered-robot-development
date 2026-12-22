# Energy

Treat household data as personal, and test real grids only with permission.
{ .subtitle }

Energy data shows how people live, and energy systems keep cities running. Do both cards before
your robot touches either.

## Treat household energy data as personal { #energy-data }

- [ ] I did this, and the check passed.

**Why:** Fine-grained readings show when people wake, cook, leave and sleep. EU data protection
authorities warned that smart meters give insights into personal routines.

**Do:**

1. Get the household's consent before you record its energy data.
2. Record at the coarsest interval your purpose allows, such as hourly instead of every second.
3. Publish only totals over many households, never one household's curve.
4. Give the data a delete date.

**Check:** Your shared data holds no single household's readings, and your consent forms match
the households in the data.

**Sources:** [Article 29 Working Party, opinion on smart metering (WP183)](https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2011/wp183_en.pdf)

**More:** [Set a delete date](../privacy/storing-and-sharing.md#delete-date)

**Not tested:** This is a practice, not a command.

## Test on a real grid or plant only with the operator's written permission { #grid-permission }

- [ ] I did this, and the check passed.

**Why:** A test on a live system can cut power for people who rely on it. In Germany, unauthorised
access to protected data is a crime (StGB §202a), and many energy operators fall under NIS2 rules.

**Do:**

1. Test in a simulator or a lab setup first.
2. Before any real system, get the operator's written permission. It names the systems, dates and limits.
3. Never connect to an operator's control network without their staff present.
4. If you find a vulnerability, tell the manufacturer first. If it does not respond, tell the BSI.

**Check:** You hold written permission that covers the system and date of your test.

**Sources:** [StGB §202a](https://www.gesetze-im-internet.de/stgb/__202a.html) ·
[BSI: NIS-2 regulated companies](https://www.bsi.bund.de/DE/Themen/Regulierte-Wirtschaft/NIS-2-regulierte-Unternehmen/nis-2-regulierte-unternehmen_node.html) ·
[BSI: reporting vulnerabilities](https://www.bsi.bund.de/DE/IT-Sicherheitsvorfall/IT-Schwachstellen/it-schwachstellen_node.html)

**More:** [Map the robot system](../guides/robot-topics.md#map)

**Not tested:** This is a practice, not a command.

---

This is not legal advice. Ask the University of Bonn
[data protection officer](https://www.uni-bonn.de/en/data-protection-policy).

**Last reviewed:** 2026-12-22
