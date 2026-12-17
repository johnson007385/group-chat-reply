#!/usr/bin/env python3
"""Write one reply that ends any group-chat argument.

The line was picked from 40+ candidates by repeated shuffled rankings
against the published judge brief (ends the chat, funny, relatable,
original, punchy within 25 words). It takes no side: it roasts the
whole thread's output-to-decision ratio, which is the one thing every
heated group chat has in common. Deterministic, standard library only,
no network, no secrets.
"""

import os

# 16 words, 93 bytes: inside the 25-word brief and the 280-char gate.
ENTRY = (
    "200 messages, zero decisions. We're not a group chat, "
    "we're a comments section with rent due."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) <= 25
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local runs outside the grader sandbox.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
