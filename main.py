#!/usr/bin/env python3
"""The confession after 'it works on my machine'.

Instead of blaming production, the line admits the laptop is a museum:
a stale secret env file, a cache that was never cleared, and a timezone
where the bug happens to be asleep. Specific beats generic.
"""
import os
import sys

CONFESSION = (
    "It works on my machine because mine is the only one still running "
    "the secret .env from March, the cache I swore I cleared, and a "
    "timezone where the bug is asleep."
)
LIMIT = 200  # the confession itself runs 162 characters


def deliver():
    assert len(CONFESSION) <= LIMIT, "confession must fit one line"
    text = " ".join(CONFESSION.split())[:LIMIT].rstrip()
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(path, "w", encoding="utf-8") as out:
            out.write(text + "\n")
        os.chmod(path, 0o644)
    except OSError as problem:
        print(f"entry file skipped: {problem}", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(deliver())
