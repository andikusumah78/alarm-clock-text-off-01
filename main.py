#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off.

Writes the one-line text an alarm clock sends at 5 A.M.
Pure stdlib, deterministic, no network.
"""

import os

LINE = "Wake up, the roosters have unionized and I'm the scab they sent at five."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert "\n" not in text, "entry must be one line"
    assert text.endswith("."), "entry must end with a period"
    # One sentence only: no terminator before the final period.
    assert not any(c in text[:-1] for c in ".!?"), "entry must be one sentence"
    assert text == " ".join(text.split()), "entry must use single spaces"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
