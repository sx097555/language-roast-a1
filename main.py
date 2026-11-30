#!/usr/bin/env python3
"""One-Line Language Roast — make.fun entry.

Writes one roast of a programming language (one line, at most 160
characters) to /output/entry.txt (and prints it). The roast targets Rust:
the borrow checker refuses to let you use your own variable, then
explains at great length why you are the problem.
"""

import os

MESSAGE = (
    "I asked Rust to borrow my own variable. It refused, cited three "
    "lifetimes, then handed me a 47-line essay explaining why I'm the problem."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(MESSAGE) <= 160, f"message is {len(MESSAGE)} chars, must be 1-160"
    assert MESSAGE.strip(), "message must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    print(MESSAGE)


if __name__ == "__main__":
    main()
