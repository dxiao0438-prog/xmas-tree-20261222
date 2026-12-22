#!/usr/bin/env python3
"""Christmas tree complaint one-liner entry."""

import os

SENTENCE = (
    "6 a.m., star bending my neck, lights toasting one side, "
    "tinsel itching, macaroni ornament stabbing me, unwatered since "
    "Tuesday: Merry Christmas, I am the only one here not getting a present."
)


def checked_sentence() -> str:
    sentence = " ".join(SENTENCE.split())
    assert 1 <= len(sentence) <= 200, len(sentence)
    assert "\n" not in sentence
    return sentence


def write_entry() -> str:
    sentence = checked_sentence()
    candidates = []
    if os.path.isdir("/output"):
        candidates.append("/output/entry.txt")
    candidates.append("./entry.txt")
    last_error = None
    for path in candidates:
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(sentence + "\n")
            return path
        except OSError as exc:  # fall through to the local fallback
            last_error = exc
    raise last_error


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
