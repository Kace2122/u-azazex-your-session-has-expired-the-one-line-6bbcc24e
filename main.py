#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry.

Writes exactly one line to /output/entry.txt: the expired-session notice,
rewritten as funny and as painful as possible. 1-199 UTF-8 chars.
Deterministic: no randomness, no time, no network, no input.
"""

LINE = "Your session expired, so your 47 tabs, your cart, and the last hour of your life are gone \u2014 please log in again and start over, bravely, from nothing."


def main() -> None:
    # Self-check: the competition requires exactly one line, 1-199 chars.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert LINE.strip() == LINE, "entry must not be only whitespace"
    print(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the artifact round-trips exactly: one line, 1-199 chars.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written entry must equal the line exactly"
    assert len(written.encode("utf-8")) <= 199, "entry must fit 199 UTF-8 bytes"


if __name__ == "__main__":
    main()
