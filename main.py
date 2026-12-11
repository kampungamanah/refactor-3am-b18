#!/usr/bin/env python3
"""One unsolicited refactor, announced with total certainty.

The program's whole job is to place a single commit-message
sentence where the make.fun harness expects to find it.
"""

import os

# Cheerful, specific, and quietly alarming about what changed.
COMMIT_MESSAGE = (
    "refactor(auth): login now recognizes users by aura — passwords "
    "were clutter, so confidence is our new second factor."
)


def emit() -> str:
    """Write the line to /output/entry.txt and return it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(COMMIT_MESSAGE + "\n")
    return COMMIT_MESSAGE


if __name__ == "__main__":
    print(emit())
