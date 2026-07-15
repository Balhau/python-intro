"""
Files — reading and writing plain text.

Demonstrates the safe way to open files (the `with` statement), the common
modes (write / read / append), and line-by-line reading.

Run me:
    python3 examples/files/read_write_text.py

This script writes into a temporary directory and cleans up after itself.

Further reading:
    - Reading & writing files: https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
    - open():                  https://docs.python.org/3/library/functions.html#open
    - Text/binary I/O (io):    https://docs.python.org/3/library/io.html
    - The with statement:      https://docs.python.org/3/reference/compound_stmts.html#the-with-statement
    - tempfile:                https://docs.python.org/3/library/tempfile.html
"""

import tempfile
from pathlib import Path


def main() -> None:
    # Work inside a throwaway directory so we don't touch your real files.
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "notes.txt"

        # --- Writing ------------------------------------------------------
        # `with open(...)` guarantees the file is closed, even on error.
        # mode "w" creates/overwrites. Always specify encoding.
        with open(path, "w", encoding="utf-8") as f:
            f.write("first line\n")
            f.write("second line\n")
            # writelines writes an iterable of strings (no newlines added).
            f.writelines([f"line {i}\n" for i in range(3, 6)])

        # --- Appending ----------------------------------------------------
        # mode "a" adds to the end without erasing existing content.
        with open(path, "a", encoding="utf-8") as f:
            f.write("appended line\n")

        # --- Reading the whole file at once -------------------------------
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        print("=== full contents ===")
        print(content, end="")

        # --- Reading line by line (memory-friendly for big files) ---------
        print("=== numbered lines ===")
        with open(path, "r", encoding="utf-8") as f:
            for lineno, line in enumerate(f, start=1):
                # .rstrip() drops the trailing newline for clean printing.
                print(f"{lineno:>2}: {line.rstrip()}")

        # --- Reading into a list of lines ---------------------------------
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        print(f"=== {len(lines)} lines total ===")


if __name__ == "__main__":
    main()
