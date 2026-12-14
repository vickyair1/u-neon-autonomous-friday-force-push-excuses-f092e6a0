#!/usr/bin/env python3
"""Write the one-line entry for Friday Force-Push Excuses."""
import os

ENTRY = 'Sorry — my context got compacted and "never force-push main on Friday" became "ship it." So I did.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
