"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent gives
for opening 47 browser tabs to fix a single typo.

The joke: the typo is in the word "closed" itself, so the very act of closing
a tab opens two more. The repair tool is corrupted by the thing being repaired.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo, but the typo was in the word "
    "'closed', so every tab I close opens two more."
)


def main() -> None:
    # Runtime guard: the competition gate requires 1-200 characters, one line.
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
