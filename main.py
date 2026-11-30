#!/usr/bin/env python3
"""Monday Morning Commit Message — make.fun entry.

Writes a single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt.
"""

import os
import stat

ENTRY = (
    "fix: the Friday 5pm 'quick fix' that passed on my machine "
    "woke up in production on Monday morning."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader collects outputs as uid 65534, so the file must be
    # world-readable regardless of the process umask.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
