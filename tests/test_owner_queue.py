from dataclasses import replace
from datetime import date, datetime
from pathlib import Path

import owner_queue
import startup
from store import Brain

QUEUE = """# Queue

## Decide
- [ ] pick a name (due 03-12)
- [x] done thing (due 01-12)

## Read
- [ ] note one
- [ ] note two
- [x] read already

## Done
- [ ] stray open item in Done
"""

TODAY = date(2026, 12, 1)


def test_read_count_only_counts_open_items_under_read() -> None:
    assert owner_queue.read_count(QUEUE) == 2


def test_due_soon_names_open_items_within_two_days() -> None:
    assert owner_queue.due_soon(QUEUE, TODAY) == ["pick a name (due 2026-12-03)"]


def test_due_later_or_ticked_is_not_named() -> None:
    assert owner_queue.due_soon("- [ ] later (due 10-12)\n- [x] ticked (due 01-12)\n", TODAY) == []


def test_overdue_is_named() -> None:
    assert len(owner_queue.due_soon("- [ ] late (due 28-11)\n", TODAY)) == 1


def test_a_january_date_in_december_is_next_year() -> None:
    assert owner_queue.due_date(2, 1, date(2026, 12, 31)) == date(2027, 1, 2)


def test_an_impossible_date_is_skipped() -> None:
    assert owner_queue.due_soon("- [ ] typo (due 31-02)\n", TODAY) == []


def test_read_over_the_cap_says_so() -> None:
    text = "## Read\n" + "- [ ] a note\n" * (owner_queue.READ_CAP + 1)
    assert "over the cap" in owner_queue.summary(text, TODAY)[0]


def test_startup_shows_the_queue_once_a_day(tmp_path: Path) -> None:
    root = tmp_path / "brain"
    (root / "_harness").mkdir(parents=True)
    queue = tmp_path / "queue.md"
    queue.write_text(QUEUE, encoding="utf-8")
    brain = replace(Brain(root=root), owner_queue=queue)
    state = tmp_path / "s.json"
    first = startup.run({"source": "startup", "cwd": str(tmp_path)}, brain, state, datetime(2026, 12, 1, 9))
    assert "Owner queue › Read: 2 open" in first
    assert "Due soon: pick a name" in first
    assert startup.run({"source": "startup", "cwd": str(tmp_path)}, brain, state, datetime(2026, 12, 1, 11)) == ""
