#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text.

Writes one witty text message (1-159 characters) that an empty desk
coffee mug would send its owner at 3 PM, begging for a refill, to
/output/entry.txt. Pure standard library.
"""

import os

# The refill text (158 characters): opens like a late-night text
# ("u up?") landed at 3 PM, gives the mug a dry-since-standup backstory
# and a coffee-ring halo, then begs with an escalating threat -- a
# missing-person report for its coffee. Clean, characterful, office-true.
TEXT = (
    "u up? It's 3 PM, I'm your mug, and I've been dry since standup. "
    "My coffee ring is now a halo. Refill me before I file a "
    "missing-person report for my coffee. ☕"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 159, f"text is {len(TEXT)} characters"
    assert TEXT.strip(), "text must not be only whitespace"
    # A text message is a single line: reject newlines and other
    # control characters so the entry stays one clean message.
    assert not any(ord(ch) < 32 or ord(ch) == 127 for ch in TEXT), (
        "text must not contain control characters or newlines"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
