#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
pair players up as "streak buddies" so a daily check-in earns a
shared badge for both, and missing a day costs the friend too.
"""

import os
import sys

SENTENCE = (
    "Give every player a 'streak buddy': when both check in on the "
    "same day, each earns a shared badge, so missing a day costs "
    "your friend too."
)

MAX_CHARS = 240
MIN_CHARS = 1
OUTPUT_PATH = "/output/entry.txt"


def validate(sentence):
    """Check the sentence fits the bounty gate: one line, 1-240 chars."""
    if not sentence or not sentence.strip():
        raise ValueError("sentence must not be empty")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if len(sentence) < MIN_CHARS or len(sentence) > MAX_CHARS:
        raise ValueError(
            "sentence must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(sentence))
        )
    if "  " in sentence:
        raise ValueError("sentence must not contain double spaces")
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a period")
    return sentence


def main():
    sentence = validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(sentence)
    print(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
