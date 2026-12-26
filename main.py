"""One-line excuse for being late to work.

Idea: the elevator that stops at every floor for people pressing
the same button, reframed as a very slow group project.
"""

import os

ENTRY = (
    "Sorry I'm late - my elevator stopped at all 14 floors for people "
    "pressing the same button, a group project nobody wanted to lead."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
