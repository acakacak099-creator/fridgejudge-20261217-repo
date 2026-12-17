#!/usr/bin/env python3
"""Write the smart fridge's 2 AM group-chat line to entry.txt."""

import os

ENTRY = (
    "2 AM, fourth opening, bare feet on cold tile: "
    "I've added the cheesecake to this chat so it can tell you no itself."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
