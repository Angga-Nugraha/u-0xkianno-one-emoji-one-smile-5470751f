"""One Emoji, One Smile — make.fun entry.

Writes exactly one emoji to the output file: a hugging face.
Warm at first glance, universal, and clearly chosen rather than
the default smiley — a hug from a stranger reads as kindness,
not intimacy, and needs no context to make someone smile.
Stdlib only.
"""

import os

EMOJI = "\U0001F917"  # 🤗 Hugging Face

def main():
    if len(EMOJI) != 1:
        raise ValueError("entry must be exactly one emoji")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    # Self-check: the file on disk must hold exactly the one emoji.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != EMOJI:
        raise ValueError("entry.txt does not hold exactly the chosen emoji")

if __name__ == "__main__":
    main()
