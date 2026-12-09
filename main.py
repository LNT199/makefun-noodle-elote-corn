"""Elote-style instant noodle upgrade.

Writes the single-paragraph entry for the make.fun bounty
"One Instant Noodle Pack, One Genius Upgrade" to entry.txt
inside the output directory.
"""

import os

# The entry: one instant noodle pack, upgraded elote-style.
ENTRY_TEXT = (
    "Char a handful of corn in the dry pot until it pops and "
    "blackens at the edges, then fold it through the noodles "
    "with lime, mayo and crumbled cotija for street-corn heat."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
