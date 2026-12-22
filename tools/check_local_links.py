"""Check relative links in Markdown files without requesting external sites."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(\s*(?:<([^>]+)>|([^\s)]+))")


def markdown_files() -> list[Path]:
    return sorted(
        path for path in ROOT.rglob("*.md")
        if not any(part.startswith(".") for part in path.relative_to(ROOT).parts)
    )


def local_targets(source: Path) -> list[tuple[str, Path]]:
    targets = []
    content = source.read_text(encoding="utf-8")
    for match in LINK_PATTERN.finditer(content):
        destination = match.group(1) or match.group(2)
        parsed = urlsplit(destination)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        relative = unquote(parsed.path)
        target = (ROOT / relative.lstrip("/")) if relative.startswith("/") else source.parent / relative
        targets.append((destination, target.resolve()))
    return targets


def main() -> int:
    failures = []
    for source in markdown_files():
        for destination, target in local_targets(source):
            if target != ROOT and ROOT not in target.parents:
                failures.append(f"{source.relative_to(ROOT)}: link escapes repository: {destination}")
            elif not target.exists():
                failures.append(f"{source.relative_to(ROOT)}: missing local target: {destination}")
    if failures:
        print("Broken local Markdown links:")
        print("\n".join(f"- {failure}" for failure in failures))
        return 1
    print(f"Checked local Markdown links in {len(markdown_files())} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
