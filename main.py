"""Write the one line to the boss that would never be sent.

The entry is deliberately specific rather than generic: it names the exact
moment (a 5:58pm Friday "quick question"), the cost (a whole weekend), the
Monday anticlimax ("let's park it"), and turns the boss's own phrase back
on him ("parking my resignation on your desk"). Deterministic, no input,
writes exactly one line of at most MAX_CHARS characters to /output/entry.txt.
"""

import os

MAX_CHARS = 200  # bounty cap: the whole entry is one line of <=200 chars

LINE = (
    "Your 'quick question' at 5:58pm Friday ate my whole weekend, "
    "and Monday you said 'let's park it' — fine, I'm parking my "
    "resignation on your desk."
)


def validate(line: str) -> str:
    """Return `line` unchanged, or raise if it breaks the bounty rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, no line breaks")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
