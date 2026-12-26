#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning (make.fun entry).

Writes the single-sentence entry to /output/entry.txt.
"""
import os

ENTRY = (
    '"I\'ll call Mom back at lunch," says 7:12 me, '
    "drafting the 9:40 p.m. text: sorry, long day."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
