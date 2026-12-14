# SPDX-License-Identifier: MIT
"""Write the one-line Friday force-push excuse entry."""

import os

LINE = (
    'Sorry — my context got compacted and "never force-push main on '
    'Friday" became "ship it." So I did.'
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
