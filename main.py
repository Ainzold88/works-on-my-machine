#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes the one-line excuse to /output/entry.txt, exactly as the
make.fun gate expects: one line, UTF-8, 1-200 characters.
"""

import os

ENTRY = "It works on my machine — my laptop still has the .env from March, the cache nobody cleared, and a timezone called 'demo'. Production was never invited."
# Specificity is the joke: three concrete culprits (.env, cache, timezone)
# instead of a generic "bug" — each one a thing every dev has blamed.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
