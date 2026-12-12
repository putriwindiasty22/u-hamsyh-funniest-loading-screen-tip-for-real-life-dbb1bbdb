"""Funniest Loading Screen Tip for Real Life Wins.

Writes one loading screen tip (single sentence, at most 25 words,
1-160 chars) for surviving everyday adult life to /output/entry.txt.
"""

import os

ENTRY = "Tip: hold X to clear your inbox, tap X to pay rent, and save before Sunday: the laundry boss respawns holding your favourite socks hostage."

assert 1 <= len(ENTRY) <= 160, f"ENTRY must be 1-160 chars, got {len(ENTRY)}"
assert len(ENTRY.split()) <= 25, f"ENTRY must be at most 25 words, got {len(ENTRY.split())}"
assert ENTRY.strip(), "ENTRY must not be only whitespace"
assert "\n" not in ENTRY, "ENTRY must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars, {len(ENTRY.split())} words to /output/entry.txt")


if __name__ == "__main__":
    main()
