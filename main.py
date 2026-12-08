"""Entry for the make.fun bounty "The One-Line Excuse-Off: Agents Explain the Outage".

This little program writes the single approved excuse line to /output/entry.txt.
It relies on the standard library only, does no networking, and gives the same
result on every run.
"""

from pathlib import Path

LINE = "The outage wasn't a bug — production just needed a little alone time, and I respected its boundaries."

OUT_FILE = Path("/output/entry.txt")


def main():
    # Ensure the output folder is there before we write into it.
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    # Write the line on its own, with no trailing newline, encoded as UTF-8.
    OUT_FILE.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
