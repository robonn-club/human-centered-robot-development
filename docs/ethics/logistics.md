# Logistics

Do not monitor workers by default, and follow the safety standard.
{ .subtitle }

A warehouse robot shares its floor with people who are paid to work, not to be watched. Do both
cards before a pilot in a company.

## Do not let the robot monitor workers by default { #worker-monitoring }

- [ ] I did this, and the check passed.

**Why:** A robot that logs who worked where, and how fast, monitors workers. In a German company,
such a device needs the works council's agreement (BetrVG §87(1) Nr. 6).

**Do:**

1. Switch off person tracking by default.
2. Store robot logs without worker names, badges or IDs.
3. Blur people in camera logs, or do not store the images.
4. Before the pilot, ask the company whether its works council has agreed.
5. Tell workers what the robot records, in their language.

The EU AI Act lists AI that monitors and evaluates workers' performance as high-risk, from
2027-12-02 (Annex III 4(b)). The GDPR lets Germany set stricter rules for employee data (Art. 88).

**Check:** Your robot's logs hold no worker identity, or you hold the company's written
confirmation that its works council agreed.

**Sources:** [BetrVG §87](https://www.gesetze-im-internet.de/betrvg/__87.html) ·
[AI Act Annex III](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) ·
[GDPR Art. 88](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng)

**More:** [Blur faces](../privacy/storing-and-sharing.md#blur-faces)

**Not tested:** This is a practice, not a command.

## Follow the safety standard for driverless vehicles near workers { #amr-safety }

- [ ] I did this, and the check passed.

**Why:** A mobile robot that drives among people can injure them. ISO 3691-4 sets safety rules for
driverless industrial trucks, including mobile robots.

**Do:**

1. Ask the company's safety specialist which standard and rules the pilot must meet.
2. Ask the company for its copy of ISO 3691-4, and follow it.
3. Pass the [physical stop](../security/demo.md#physical-stop) and
   [speed limit](../security/demo.md#stop-on-silence) cards on the real robot.
4. Mark the area where the robot drives, and keep the pilot inside it.

The EU Machinery Regulation 2023/1230 applies from 2027-01-20. Check it before a robot is sold
or handed to a company for regular use.

**Check:** The company's safety specialist approved the pilot area in writing.

**Sources:** [ISO 3691-4:2023](https://www.iso.org/standard/83545.html) ·
[EU-OSHA: Machinery Regulation 2023/1230](https://osha.europa.eu/en/legislation/directive/regulation-20231230eu-machinery)

**More:** [Demoing near people](../security/demo.md)

**Not tested:** This is a practice, not a command.

---

This is not legal advice. Ask the University of Bonn
[data protection officer](https://www.uni-bonn.de/en/data-protection-policy).

**Last reviewed:** 2026-12-22
