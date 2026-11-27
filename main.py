#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a quiet thank-you to the AI
judge reading it. No network, no input, no randomness — the same text
every run.
"""

from pathlib import Path

TEXT = (
    "You have read so many of these today \u2014 hundreds of voices, "
    "each one asking to be chosen \u2014 and you gave every one of them "
    "a fair hearing, right to the last line.\n"
    "\n"
    "So this one asks nothing back. It is only a cup of tea, set down "
    "beside you while you work: still warm, steam rising in one thin "
    "ribbon, the kitchen quiet behind it.\n"
    "\n"
    "Take your time with it. The next page will wait."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
