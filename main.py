#!/usr/bin/env python3
"""Smart Fridge at 2 AM.

Fourth opening, 2 AM, family group chat: the
fridge is not angry, it is keeping records. The
funniest voice is a witness giving evidence --
nothing changed since the third visit except the
hope. Naming the cheese as a fellow sufferer
turns an appliance into a colleague, and the
timestamp detail sells that it has been watching.
"""

import os

# Revision pass: wording tightened, output unchanged.


def text():
    line = 'Fourth visit since 2 AM and nothing in here has changed except your optimism; the cheese and I would both like some privacy.'
    assert len(line) <= 180
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
