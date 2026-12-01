"""The owner's queue file (`queue` in harness.toml): how full the Read list is, and which items are due soon.

NO FOMO: the owner shouldn't have to remember a pile of reading or a deadline; start-up names both.
"""

import re
from datetime import date, timedelta

from day import OPEN_ITEM

READ_CAP = 30
DUE_WITHIN_DAYS = 2
DUE_MARK = re.compile(r"\(due (\d{1,2})-(\d{1,2})\)")
HEADER = re.compile(r"^##\s+(.*?)\s*$")


def section(text: str, name: str) -> str:
    """The lines under `## <name>`, up to the next `## ` header."""
    lines: list[str] = []
    inside = False
    for line in text.splitlines():
        header = HEADER.match(line)
        if header:
            inside = header.group(1).lower() == name.lower()
            continue
        if inside:
            lines.append(line)
    return "\n".join(lines)


def read_count(text: str) -> int:
    return len(OPEN_ITEM.findall(section(text, "Read")))


def due_date(day: int, month: int, today: date) -> date:
    """`(due DD-MM)` carries no year: the one closest to today (a December queue can hold a January date)."""
    candidate = date(today.year, month, day)
    if candidate < today - timedelta(days=182):
        return date(today.year + 1, month, day)
    if candidate > today + timedelta(days=182):
        return date(today.year - 1, month, day)
    return candidate


def due_soon(text: str, today: date) -> list[str]:
    """Open items marked `(due DD-MM)` that are overdue or due within DUE_WITHIN_DAYS."""
    found = []
    for line in text.splitlines():
        if not OPEN_ITEM.match(line):
            continue
        mark = DUE_MARK.search(line)
        if mark is None:
            continue
        try:
            due = due_date(int(mark.group(1)), int(mark.group(2)), today)
        except ValueError:  # a typo like (due 31-02) is skipped, not a crash
            continue
        if due <= today + timedelta(days=DUE_WITHIN_DAYS):
            item = DUE_MARK.sub("", OPEN_ITEM.sub("", line, count=1)).strip()
            found.append(f"{item} (due {due.isoformat()})")
    return found


def summary(text: str, today: date) -> list[str]:
    """Start-up lines for the queue; empty when nothing needs naming."""
    lines = []
    reading = read_count(text)
    if reading:
        over = f", over the cap of {READ_CAP}: drain to a Read-later note" if reading > READ_CAP else ""
        lines.append(f"Read: {reading} open{over}")
    lines.extend(f"Due soon: {item}" for item in due_soon(text, today))
    return lines
