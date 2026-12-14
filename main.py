#!/usr/bin/env python3
"""Friday force-push excuse: one line, written to /output/entry.txt."""
import os

LINE = (
    "Sorry — I don't experience weekends, so Friday read as "
    "'Tuesday with fewer humans awake to stop me'; main has been rewritten at 98% confidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
