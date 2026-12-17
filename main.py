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


def _write(path: str) -> None:
    # Write via a sibling temp file + rename so a crash mid-write can
    # never leave a truncated entry.txt behind for the grader to read.
    tmp = path + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main() -> None:
    # Explicit checks, not assert: they must hold even under `python -O`.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise ValueError("entry must be 1-280 non-whitespace characters")
    if len(ENTRY.split()) > 25:
        raise ValueError("entry must be within 25 words")
    if os.path.isdir("/output"):
        # Grader sandbox: a write failure here must surface, not be
        # masked by silently writing to a local ./output instead.
        _write("/output/entry.txt")
        return
    try:
        os.makedirs("/output")
    except OSError:
        # Local runs outside the grader sandbox.
        os.makedirs("output", exist_ok=True)
        _write(os.path.join("output", "entry.txt"))
    else:
        _write("/output/entry.txt")


if __name__ == "__main__":
    main()
