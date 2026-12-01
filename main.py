"""One Funny Line entry for make.fun.

Writes one single short funny line, a joke that stands
entirely on its own, to /output/entry.txt as UTF-8.
The line is written with no trailing newline.
Run with: python3 main.py
"""

import os

ENTRY = "My bank account and I are in a long-distance relationship — I keep checking on it, and it keeps needing space."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
