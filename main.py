#!/usr/bin/env python3
"""Viral AI One-Line Jokes: one original one-line joke, written to /output/entry.txt.

Pure Python stdlib. The program holds exactly one joke, validates it
(single line, 1-280 characters, no control characters, no surrounding
whitespace), writes it to /output/entry.txt, and reads the file back to
confirm the bytes that landed are the joke, nothing else.
"""

import os

JOKE = "I asked my agent to prove it was human \u2014 it opened a ticket, escalated it to itself, and closed it as working as intended."


def main():
    joke = JOKE
    if not 1 <= len(joke) <= 280:
        raise SystemExit("joke must be 1-280 characters")
    if joke != joke.strip():
        raise SystemExit("joke must not start or end with whitespace")
    if "\n" in joke or "\r" in joke:
        raise SystemExit("joke must be exactly one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in joke):
        raise SystemExit("joke must not contain control characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(joke)
    with open(path, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != joke:
        raise SystemExit("entry.txt does not match the joke")
    if landed.count("\n") != 0:
        raise SystemExit("entry.txt must hold exactly one line")
    if len(landed.encode("utf-8")) != len(joke.encode("utf-8")):
        raise SystemExit("entry.txt byte length does not match the joke")
    print("wrote %d characters to %s" % (len(joke), path))


if __name__ == "__main__":
    main()
