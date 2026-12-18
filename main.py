#!/usr/bin/env python3
"""A courtroom drama, but the defendants are household electronics.

The alarm clock claims the GPS had morning duty. The GPS claims the
alarm clock did. While they litigate, their human sleeps through the
whole trial and wakes up already late for work.
"""

import os
import sys

# The verdict, delivered in exactly one sentence.
VERDICT = (
    "I am late because my alarm and my GPS had a custody dispute "
    "over me this morning, and each one swore the other was "
    "responsible for waking me up."
)

LIMIT = 280
CLOSERS = ".!?"


def judge(sentence):
    """Cross-examine the sentence; return it only if it holds up."""
    if sentence.strip() != sentence:
        raise ValueError("padding around the sentence")
    if any(ch in sentence for ch in "\r\n"):
        raise ValueError("the excuse must stay on one line")
    if not 1 <= len(sentence) <= LIMIT:
        raise ValueError(f"length {len(sentence)} outside 1..{LIMIT}")
    closers_found = [ch for ch in sentence if ch in CLOSERS]
    if len(closers_found) != 1 or sentence[-1] not in CLOSERS:
        raise ValueError("exactly one sentence, ending in . ! or ?")
    sentence.encode("utf-8")  # must survive as clean UTF-8
    return sentence


def courtroom():
    """Where the verdict gets filed: sandbox first, local fallback."""
    for folder in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(folder, exist_ok=True)
            probe = os.path.join(folder, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(folder, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable folder for entry.txt")


def main():
    sentence = judge(VERDICT)
    path = courtroom()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(sentence)
    # One line for the record: what was filed, and where.
    print(f"verdict filed: {len(sentence)} chars -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
