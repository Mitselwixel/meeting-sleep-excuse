#!/usr/bin/env python3
"""Write one funny excuse for falling asleep in a meeting.

The joke leans on a concrete waking-up moment: a snore loud enough to
bounce off the whiteboard, an intern who mistakes it for applause-worthy
agreement, and a budget vote nobody actually cast. The output is exactly
one line, capped well under the 160-character limit.
"""

import os

EXCUSE = (
    "I only woke up when my snore bounced off the whiteboard and the "
    "intern started clapping, thinking it was my yes vote on the budget cuts."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
