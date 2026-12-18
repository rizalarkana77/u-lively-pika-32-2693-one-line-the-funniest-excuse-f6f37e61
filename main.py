#!/usr/bin/env python3
"""Emit a one-sentence excuse for being late to work.

The joke: the alarm clock and the GPS are locked in a custody dispute
over the sleeper, each swearing the other one was on wake-up duty, so
nobody actually woke anybody up.
"""

import sys
from pathlib import Path

EXCUSE = (
    "I am late because my alarm and my GPS had a custody dispute over "
    "me this morning, and each one swore the other was responsible for "
    "waking me up."
)
MAX_CHARS = 280
SENTENCE_ENDINGS = (".", "!", "?")


def check_excuse(text):
    """Return text unchanged, or raise ValueError if it breaks a rule."""
    problems = []
    if not text:
        problems.append("excuse is empty")
    if len(text) > MAX_CHARS:
        problems.append(f"excuse runs {len(text)} chars, cap is {MAX_CHARS}")
    if text != text.strip():
        problems.append("excuse has padding at an edge")
    if "\n" in text or "\r" in text:
        problems.append("excuse spills onto a second line")
    endings = [mark for mark in SENTENCE_ENDINGS if mark in text]
    if sum(text.count(mark) for mark in endings) != 1:
        problems.append("excuse must carry exactly one sentence ending")
    if not text.endswith(SENTENCE_ENDINGS):
        problems.append("excuse must close with . ! or ?")
    if problems:
        raise ValueError("; ".join(problems))
    text.encode("utf-8")
    return text


def pick_destination():
    """Prefer the sandbox output folder, else a local one."""
    sandbox = Path("/output")
    try:
        sandbox.mkdir(parents=True, exist_ok=True)
        probe = sandbox / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return sandbox / "entry.txt"
    except OSError:
        local = Path.cwd() / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def run():
    excuse = check_excuse(EXCUSE)
    destination = pick_destination()
    destination.write_text(excuse, encoding="utf-8")
    print(f"excuse saved ({len(excuse)} chars) -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
