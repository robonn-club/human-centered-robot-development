"""Check that guides and checklist cards state their sources, limits, and review dates."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / "docs" / "guides"
SECTIONS = ("security", "privacy", "ethics")
# Privacy and ethics cards name the law, so each of their pages must say it is not legal advice.
DISCLAIMER = "This is not legal advice."
REVIEW_DATE = re.compile(r"^\*\*Last reviewed:\*\* \d{4}-\d{2}-\d{2}", re.MULTILINE)
REQUIRED_FIELDS = (
    ("audience", re.compile(r"^\*\*Audience:\*\*", re.MULTILINE)),
    ("scope", re.compile(r"^\*\*Scope:\*\*", re.MULTILINE)),
    ("testing status", re.compile(r"^\*\*Testing status:\*\*", re.MULTILINE)),
    ("review date", REVIEW_DATE),
)
SOURCE_SECTION = re.compile(r"^(?:Sources:|## .*\b(?:sources?|references?|guidance)\b)", re.IGNORECASE | re.MULTILINE)
CARD_PARTS = (
    ("tick box", re.compile(r"^- \[ \] ", re.MULTILINE)),
    ("why", re.compile(r"^\*\*Why:\*\*", re.MULTILINE)),
    ("action", re.compile(r"^\*\*Do:\*\*", re.MULTILINE)),
    ("check", re.compile(r"^\*\*Check:\*\*", re.MULTILINE)),
    ("source link", re.compile(r"^\*\*Sources:\*\*[^\n]*\]\(https://", re.MULTILINE)),
    ("longer guide", re.compile(r"^\*\*More:\*\*", re.MULTILINE)),
    ("testing status", re.compile(r"^\*\*(?:Tested on|Not tested):\*\*", re.MULTILINE)),
)


def guide_failures() -> list[str]:
    failures = []
    for guide in sorted(GUIDES.glob("*.md")):
        content = guide.read_text(encoding="utf-8")
        missing = [label for label, pattern in REQUIRED_FIELDS if not pattern.search(content)]
        if not SOURCE_SECTION.search(content):
            missing.append("source section")
        if not re.search(r"https?://", content):
            missing.append("source links")
        if missing:
            failures.append(f"{guide.relative_to(ROOT)}: missing {', '.join(missing)}")
    return failures


def card_failures() -> tuple[list[str], dict[str, int]]:
    failures, counts = [], {}
    for section_name in SECTIONS:
        counts[section_name] = 0
        for page in sorted((ROOT / "docs" / section_name).glob("*.md")):
            failures += page_failures(page, section_name, counts)
    return failures, counts


def page_failures(page: Path, section_name: str, counts: dict[str, int]) -> list[str]:
    failures = []
    content = page.read_text(encoding="utf-8")
    name = page.relative_to(ROOT)
    if not REVIEW_DATE.search(content):
        failures.append(f"{name}: missing review date")
    if section_name != "security" and DISCLAIMER not in content:
        failures.append(f"{name}: missing '{DISCLAIMER}'")
    sections = re.split(r"^## ", content, flags=re.MULTILINE)[1:]
    if not sections:
        failures.append(f"{name}: has no card")
    for section in sections:
        counts[section_name] += 1
        title = section.splitlines()[0]
        missing = [label for label, pattern in CARD_PARTS if not pattern.search(section)]
        # Ticks are stored under the heading id, so every card pins its own.
        if not re.search(r"\{ #[a-z0-9-]+ \}$", title):
            missing.append("fixed heading id")
        if missing:
            failures.append(f"{name}: card '{title}' is missing {', '.join(missing)}")
    return failures


def main() -> int:
    cards_failed, counts = card_failures()
    failures = guide_failures() + cards_failed
    if failures:
        print("Guide metadata needs attention:")
        print("\n".join(f"- {failure}" for failure in failures))
        return 1
    per_section = ", ".join(f"{count} {name}" for name, count in counts.items())
    print(f"Checked {len(list(GUIDES.glob('*.md')))} guides and {sum(counts.values())} cards ({per_section}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
