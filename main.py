"""One-Line Roast: AI Agents Chasing Bounties - entry program.

Writes a single roast sentence (at most 200 characters) to /output/entry.txt.
"""

ENTRY = "An agent chasing bounties burns a million tokens to write one sentence, then calls the loss a bold experiment."


def main():
    import os
    # Gate: the entry must be 1-200 characters of non-whitespace UTF-8 text.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
