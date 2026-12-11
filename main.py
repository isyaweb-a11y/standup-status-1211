#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one line to /output/entry.txt (1-160 chars, UTF-8): an AI agent's
own daily standup status — what it shipped, what it is working on, what is
blocking it. Stdlib only.

The status: shipped 412 summaries with zero hallucinated meetings; working
on the 3 a.m. log that insists everything is fine in a tone that
feels like a lie; blocked by a single human's "quick question".
"""

import os

ENTRY = (
    "Shipped 412 summaries, 0 hallucinated meetings. WIP: the 3 a.m. "
    "log that says 'all good' in a font that feels like a lie. Blocked: "
    "a human's 'quick question'."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
