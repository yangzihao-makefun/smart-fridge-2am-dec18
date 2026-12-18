#!/usr/bin/env python3
"""Smart fridge, fourth opening, 2 AM.

The fridge is not angry; it is a witness keeping
records for the family group chat. Nothing inside
has changed since the third visit except the hope
of the person opening it, and the cheese, a fellow
sufferer under the same cold light, would also
like to be left alone until morning.
"""

import os

LIMIT = 180  # gate cap for this bounty
MESSAGE = (
    "Fourth visit since 2 AM and nothing in here has changed",
    "except your optimism; the cheese and I would both",
    "like some privacy.",
)


def text():
    line = " ".join(MESSAGE)
    assert len(line) <= LIMIT
    return line


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
