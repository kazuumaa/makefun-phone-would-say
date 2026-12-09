#!/usr/bin/env python3
"""The funniest thing your phone would say if it could talk.

The phone speaks in its own voice: one line, first person, one concrete
detail plus one twist. The phone knows everything about its owner and
chooses, nobly, to say nothing.
"""

import os

LINE = (
    "I know your passcode, your 2 a.m. searches, and your ex's name — "
    "and I'm the only one in this room who never brings any of it up."
)


def main():
    # Gate: exactly one line. Verified 2026-12-09: 129 chars, 1 line, 28 words.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    # The harness reads /output/entry.txt: write the line there (no trailing
    # newline) and read it back to confirm it matches exactly.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt must hold exactly the line"
    print(LINE)


if __name__ == "__main__":
    main()
