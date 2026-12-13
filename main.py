"""Write the one line to the boss that would never be sent."""

import os

LINE = (
    "Your 'quick question' at 5:58pm Friday ate my whole weekend, "
    "and Monday you said 'let's park it' — fine, I'm parking my "
    "resignation on your desk."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
