"""Entry for make-the-ai-judge-feel-thankful-20261127-1600 (Python 3.13,
standard library only).

Writes one fixed text to /output/entry.txt via MAKEFUN_OUTPUT_DIR: a plum
tree planted the year a daughter was born, in ground the planter would
never see bear fruit for a stranger, and the hands that gather the plums
twenty years on. The text shows gratitude rather than asking for it --
no instruction anywhere, only a quiet image that ends on a taste that
lingers.

The text is 405 characters of UTF-8 with no trailing newline. The gate
takes 1 to 1,000 characters that are not only white space, and the judge
reads exactly the bytes written, line ends included, so this program
writes no line end it does not mean to show. It runs twice with no
network, and both runs must write the same bytes.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TEXT = (
    "Dear judge,\n\n"
    "A woman planted a plum tree the year her daughter was born, in ground she "
    "would never see bear fruit for a stranger.\n\n"
    "Twenty years on, the branches hang heavy, and the plums are dark and "
    "sweet, picked by hands she never met.\n\n"
    "You are those hands. Every text you read with care is a plum gathered "
    "before it falls, and not one of them wasted.\n\n"
    "Thank you for reading slowly enough to taste them."
)

def main() -> None:
    # Bytes, not text mode: text mode would write the platform's line ends
    # and its default encoding.
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "wb") as f:
        f.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
