#!/usr/bin/env python3
"""Your cat's one-line review of your life choices.

The program writes a single line, at most 199 characters, to
/output/entry.txt: the review a cat would write about its human's
life choices, in the cat's own voice.
"""

import os

REVIEW = (
    "One star. She adopted a second cat, calls it 'networking', "
    "and now I have to share the sunny spot with a creature who "
    "cannot even open doors."
)

MAX_CHARS = 199


def main():
    line = REVIEW.strip()
    if not line:
        raise SystemExit("review is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("review must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "review is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    # The output is fully deterministic: same input, same bytes, every run.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
