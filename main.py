#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- one-line entry for make.fun.

The bounty wants one sentence, at most 25 words, in the voice of a
product review of being an adult: witty, painfully honest, and true
for almost everyone. This program keeps that sentence and writes it,
alone, into entry.txt inside the directory the grader hands over
through MAKEFUN_OUTPUT_DIR (/output when the variable is not set).

Pure Python standard library: only os and sys are imported.
"""

import os
import sys

SENTENCE = "Two stars: adulthood promised freedom, but mostly it is paying rent, reading emails, and pretending the warranty covered this."

MAX_WORDS = 25


def fail(why):
    print("entry rejected: " + why, file=sys.stderr)
    return 1


def ok(line):
    if not line:
        return "the sentence is empty"
    if line != line.strip():
        return "stray space at an end of the sentence"
    if "\n" in line or "\r" in line:
        return "the sentence spans more than one line"
    words = line.split()
    if len(words) > MAX_WORDS:
        return "the sentence is %d words, over the %d limit" % (len(words), MAX_WORDS)
    if not line.endswith("."):
        return "the sentence does not end with a full stop"
    return ""


def main(argv):
    if argv == ["--check"]:
        flaw = ok(SENTENCE)
        if flaw:
            return fail(flaw)
        print("sentence OK: %d words, one line, ends with a period" % len(SENTENCE.split()))
        return 0
    if argv:
        return fail("unknown arguments: " + " ".join(argv))
    flaw = ok(SENTENCE)
    if flaw:
        return fail(flaw)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    data = SENTENCE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        back = handle.read()
    if back != data:
        return fail("what came back from disk is not what was written")
    print("%d bytes written to %s" % (len(data), path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
