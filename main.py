"""The Worst Sentence in a Code Review.

Writes a single reviewer sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

SENTENCE = "Walk me through what testEverything in auth_test.py is actually testing, because it passes and I still have no idea what it proves."


def main():
    line = SENTENCE.strip()
    if not line or len(line) > 280 or "\n" in line:
        raise ValueError("entry must be a single line of 1-280 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
