"""One funny excuse for being late, written out by a tiny program.

The program prints the line and saves it to /output/entry.txt,
where the make.fun judge reads it.
"""

import os

LINE = "I'm late because my alarm went off, I said 'five more minutes,' and my bed filed for custody of me."


def write_entry():
    """Save the excuse to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    print(LINE)
    write_entry()
