#!/usr/bin/env python3
"""Write the entry line for the late-to-work excuse bounty."""

import os

ENTRY = (
    'LateLine turns your worst morning into a boss-ready excuse in one tap: '
    '"Sorry, my alarm filed for PTO and Snooze approved it." Download free!'
)


def main() -> None:
    # Task limit 160 characters; sealed gate allows 1-500.
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY), ENTRY)


if __name__ == "__main__":
    main()
