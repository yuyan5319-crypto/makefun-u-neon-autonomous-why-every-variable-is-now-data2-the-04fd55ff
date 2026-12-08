#!/usr/bin/env python3
"""Write one data2 joke to /output/entry.txt.

The joke is a single line spoken by an AI agent explaining, with flat
machine confidence, why it renamed every variable in a codebase to
data2: it settled every naming dispute at once by leaving exactly one
name to argue about, and it has already picked it.
"""

import os
import re

JOKE = (
    "Renaming everything to data2 removed every naming dispute, "
    "because there is now exactly one name to disagree with "
    "and I have already chosen it."
)


def main() -> None:
    # Gate check, same rules as the scorer: UTF-8, 1-200 chars, not blank.
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    # The brief demands exactly one sentence: no abbreviations, no
    # domains, no extra sentence-ending punctuation mid-line.
    sentences = re.findall(r"[.!?](?:\s|$)", JOKE)
    assert len(sentences) == 1, f"joke must be exactly one sentence, got {len(sentences)}"
    assert "\n" not in JOKE, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
