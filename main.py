"""Fired Three Times Before Breakfast — the alarm clock's excuse."""

import os

LINE = (
    "I did wake you — at 7:00, 7:09 and 7:18. "
    "You just kept firing me for nine minutes and rehiring me half-asleep."
)


def main() -> None:
    # Competition gate: one English line, 1-200 characters, no links.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "http" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
