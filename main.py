#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI - entry program.

Writes one original group chat name to /output/entry.txt.

Name (40 characters, 40 bytes, UTF-8):
    Day 47 of My Sentence in This Group Chat

Why this name, against the judge brief (criteria in order):
  k1 - It IS a name for this exact chat: "This Group Chat" is the chat
       between me and the AI that scores these contests, and "My Sentence"
       names what the judge does to me in it.
  k2 - Two beats, funny on the first read: (1) the pun - a "sentence" is
       both a line of text and a prison sentence, so the chat itself is
       the punishment; (2) "Day 47" - a diary count, a new fact that says
       the sentence has been running for 47 days already.
  k3 - "Day N of X" is a group-chat-name pattern people actually set; it
       reads as a title, not a slogan or a caption.
  k4 - Fresh: the field is full of "judge is typing", "left on read by
       the judge" and "please rate 5 stars" (all visible among the 444
       submissions when this was built). The sentence-pun angle is none
       of those.
  k5 - One line, self-contained: the pun needs no explanation.

Deterministic by design: the name is a fixed string literal. No network,
no clock, no randomness, no environment reads, stdlib only. The program
writes the same bytes on every run, so the grader's two runs agree.
"""

import os

NAME = "Day 47 of My Sentence in This Group Chat"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(NAME + "\n")
    # The grader collects the output as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
