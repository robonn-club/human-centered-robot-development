# Running a study with people

Get approval, consent and codes before the first participant.
{ .subtitle }

A user study, an interview or a test with volunteers involves people, not only a robot. Do these
three cards before you recruit anyone.

## Ask whether your study needs an ethics vote { #ethics-vote }

- [ ] I did this, and the check passed.

**Why:** An ethics committee checks risks to participants that you may not see. Journals and
conferences may ask for its vote later, when it is too late to get one.

**Do:**

1. Ask your supervisor whether the study needs an ethics vote.
2. At the University of Bonn, the Medical Faculty's ethics committee currently handles these
   votes, for non-medical studies as well.
3. Download its checklist and form for non-medical research, and apply through ethikPool.
4. Send a signed cover letter in German, the form, participant information, a consent form, your
   CV and the study plan.
5. Add your recruitment material and questionnaires.

**Check:** You hold the committee's reply in writing, or your supervisor's written note that no
vote is needed.

**Sources:** [University of Bonn: research ethics](https://www.uni-bonn.de/de/forschung-lehre/angebote-fuer-forschende-und-lehrende/forschungsfoerderung/ethik) ·
[Ethics committee: non-medical research](https://ethik.meb.uni-bonn.de/nicht-medizinische-forschungsvorhaben/)

**More:** [Get informed consent](#informed-consent)

**Not tested:** This is a practice, not a command.

## Get informed consent, and make withdrawal easy { #informed-consent }

- [ ] I did this, and the check passed.

**Why:** Consent counts only if people understood what they agreed to. The GDPR lets them
withdraw at any time, as easily as they agreed (Art. 7(3)).

**Do:**

1. Start from the ethics committee's sample participant information.
2. Say in plain words what the study does, what you record, its risks, and how long you keep data.
3. Say that taking part is voluntary, and that stopping has no disadvantage.
4. Give one simple way to withdraw, such as a message that names the participant's code.
5. Keep signed consent forms apart from the study data.

**Check:** A friend reads the information and explains the study back to you correctly. Your
withdrawal route works in a test run.

**Sources:** [GDPR Art. 7](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) ·
[Ethics committee: forms and samples](https://ethik.meb.uni-bonn.de/nicht-medizinische-forschungsvorhaben/)

**More:** [Keep study data under codes](#pseudonymous-data)

**Not tested:** This is a practice, not a command.

## Keep study data under codes, not names { #pseudonymous-data }

- [ ] I did this, and the check passed.

**Why:** Codes protect participants when a data file leaks. The GDPR names this as a safeguard
for research (Art. 89(1)).

**Do:**

1. Give each participant a code, such as `P01`.
2. Keep the list that links names to codes in one encrypted file, apart from the data.
3. Write only codes into data files, notes and file names.
4. Delete the name list once you no longer need to contact anyone.

Coded data still counts as personal data, because the name list can undo the codes. Treat it
with the same care.

**Check:** Put the names in `names.txt`, outside the data folder. This command prints no file
name; any file it prints still holds a name.

```bash
grep -r -i -l -F -f names.txt data/
```

The check reads text files only. Look through recordings, photos and PDFs yourself.

**Sources:** [GDPR Art. 89](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) ·
[Article 29 Working Party, opinion on anonymisation (WP216)](https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf)

**More:** [Storing and sharing data](../privacy/storing-and-sharing.md)

**Tested on:** Ubuntu 26.04 and 24.04 containers, 2026-12-22. The check printed the file with two
names, and nothing after the names became codes.

---

This is not legal advice. Ask the University of Bonn
[data protection officer](https://www.uni-bonn.de/en/data-protection-policy).

**Last reviewed:** 2026-12-22
