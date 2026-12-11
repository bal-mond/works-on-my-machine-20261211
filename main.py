#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "because my machine is an accomplice: SKIP_AUTH=true in a March .env, "
    "my admin cookie cached, clock set to Jakarta — prod had none of it, "
    "and the CEO found out in the live demo at 09:04."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
