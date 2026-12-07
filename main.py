"""The Friday Ship Lie-Off — entry for make.fun bounty
u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.

Writes the one-line lie to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

TEXT = """Nobody uses the app on weekends, which makes Saturday the perfect time for 40,000 people to discover the bug together.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
