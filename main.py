"""Entry program for u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af.

Writes the cat's one-line review of its human to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is at most 120 characters, as the competition gate requires.
"""

import os

# The line is a one-star review in the cat's voice: it opens with the verdict,
# stacks three concrete house details (locked bathroom door, sat-on laptop,
# the 3am interrogation) and lands on the deadpan closer "Zoomies, sir."
ENTRY = 'One star: he locked the bathroom door, sat on MY laptop, and at 3am woke up asking what I was doing. Zoomies, sir.'


def main():
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1-120")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
