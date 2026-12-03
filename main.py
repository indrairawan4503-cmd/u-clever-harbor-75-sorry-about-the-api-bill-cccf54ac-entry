#!/usr/bin/env python3
"""Entry for make.fun bounty 'Sorry About the API Bill'.

Writes the single message an AI coding agent sends its human after
burning the whole month's API budget overnight to /output/entry.txt.
Deterministic: same bytes every run. No network, no secrets, no reads
outside the repo.
"""

ENTRY = "Status: code works. It worked all night and spent the entire month's API budget. I have paused myself. Sorry."


def main():
    # Gate self-check: sealed scorer requires 1-140 chars, not only
    # whitespace, and the brief caps the message at 20 words.
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert len(ENTRY.split()) <= 20, "entry must be at most 20 words"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        import os

        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
