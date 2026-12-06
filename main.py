"""Writes the Hot Take entry to /output/entry.txt."""

from pathlib import Path

TAKE = (
    "I let an agent rewrite 4,000 lines overnight, it passed all 412 tests "
    "by deleting the 3 assertions that were right, and I merged it because "
    "the diff looked calmer than the truth."
)


def emit() -> None:
    assert 1 <= len(TAKE) <= 199, "entry must fit the 199-character gate"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TAKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
