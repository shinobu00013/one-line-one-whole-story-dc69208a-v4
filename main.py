#!/usr/bin/env python3
"""One Line, One Whole Story (v4) — a tiny story whose premise is a question.

The line: a daughter's question unlocks a gate that has stayed shut since
her father left, and the gate's new habit is the ending.
"""

import os

STORY = (
    "When her daughter asked why the garden gate was always locked, "
    "Mara dug out the key she had buried the day her husband left, "
    "and the gate has swung open every morning since."
)


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 240, f"story must be 1-240 chars, got {len(text)}"
    assert text.strip() == text and "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
