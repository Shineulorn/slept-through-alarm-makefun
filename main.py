"""An excuse delivered with a straight face."""

from pathlib import Path

# The mattress has so far declined to comment.
ALARM_LINE = (
    "I didn't oversleep; my mattress and I are in a committed "
    "relationship and it asked me to stay."
)
CAP = 140


def confess() -> None:
    assert 1 <= len(ALARM_LINE) <= CAP, len(ALARM_LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ALARM_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    confess()
