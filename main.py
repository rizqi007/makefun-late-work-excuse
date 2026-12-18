#!/usr/bin/env python3
"""One-line excuse for being late to work."""

LINE = "Sorry I'm late, my cat sat on my alarm and legally became my manager for the morning."


def main():
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
