"""Promote explicitly ready, due journal entries. Dry run unless --apply is used."""

import argparse
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

READY = "<!-- ready-for-journal -->"


def plan(root, today):
    pending = []
    for source in sorted((root / "queue").glob("*.md")):
        if source.is_symlink():
            raise ValueError(f"Refusing symlink: {source.name}")
        day = date.fromisoformat(source.stem)
        if source.stem != day.isoformat():
            raise ValueError(f"Use YYYY-MM-DD filenames: {source.name}")
        text = source.read_text(encoding="utf-8")
        if not text.startswith(READY + "\n") or day > today:
            continue
        destination = root / "updates" / source.name
        if destination.exists() or destination.is_symlink():
            raise ValueError(f"Existing journal entry must not be overwritten: {source.name}")
        if not text.splitlines()[1].startswith(f"# {day.isoformat()} — "):
            raise ValueError(f"Missing dated title: {source.name}")
        for heading in ("## Evidence", "## Limitations"):
            if heading not in text.splitlines():
                raise ValueError(f"Missing {heading}: {source.name}")
            section = text.split(heading, 1)[1].split("\n## ", 1)[0].strip()
            if not section:
                raise ValueError(f"Empty {heading}: {source.name}")
        pending.append((source, destination))
    return pending


def publish(root, today, apply=False):
    pending = plan(root, today)  # Validate the entire queue before changing any file.
    if apply and pending:
        for source, destination in pending:
            source.rename(destination)
        entries = sorted((root / "updates").glob("????-??-??.md"), reverse=True)
        index = "# Development journal\n\n" + "".join(
            f"- [{p.stem}]({p.name})\n" for p in entries
        )
        (root / "updates" / "README.md").write_text(index, encoding="utf-8")
    return [source.name for source, _ in pending]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    today = datetime.now(ZoneInfo("Asia/Dubai")).date()
    names = publish(root, today, args.apply)
    print(("Published: " if args.apply else "Would publish: ") + (", ".join(names) or "nothing"))
