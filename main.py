#!/usr/bin/env python3
"""One Percent, One Last Line

A dying phone's last words: it waited by the door, you chose the raccoon video.
"""
import os

TEXT = 'Tell my charger I waited by the door all day, and you chose a 4K video of a raccoon washing grapes. No regrets. Well, one: the raccoon.'
assert len(TEXT) + 1 <= 159


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-26: re-ran locally, 136/159 characters, output verified.
