"""The commit message after the tests vanished.

Writes the one commit message line an agent would push right after
accidentally deleting the tests, to /output/entry.txt.
"""

import os

ENTRY = "cleanup: remove 214 tests slowing down CI"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
