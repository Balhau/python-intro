"""
Files — reading and writing CSV data.

CSV (comma-separated values) is the lingua franca of tabular data. The stdlib
`csv` module handles quoting and escaping so you don't have to.

Run me:
    python3 examples/files/csv_example.py

Further reading:
    - csv module:      https://docs.python.org/3/library/csv.html
    - DictReader:      https://docs.python.org/3/library/csv.html#csv.DictReader
    - DictWriter:      https://docs.python.org/3/library/csv.html#csv.DictWriter
    - Dialects/format: https://docs.python.org/3/library/csv.html#dialects-and-formatting-parameters
"""

import csv
import tempfile
from pathlib import Path


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "people.csv"

        rows = [
            {"name": "Ada", "role": "engineer", "age": 36},
            {"name": "Grace", "role": "admiral", "age": 45},
            {"name": "Linus", "role": "maintainer", "age": 30},
        ]

        # --- Writing with DictWriter --------------------------------------
        # newline="" is required by the csv module to avoid blank rows.
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "role", "age"])
            writer.writeheader()          # writes the column names
            writer.writerows(rows)        # writes all data rows

        print("=== raw file ===")
        print(path.read_text(encoding="utf-8"), end="")

        # --- Reading with DictReader --------------------------------------
        # Each row becomes a dict keyed by the header row.
        print("=== parsed rows ===")
        with open(path, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            people = list(reader)

        for person in people:
            # Note: everything read from CSV is a string; cast as needed.
            print(f"  {person['name']} ({person['role']}), "
                  f"age {int(person['age'])}")

        # --- A tiny bit of analysis ---------------------------------------
        avg_age = sum(int(p["age"]) for p in people) / len(people)
        print(f"average age = {avg_age:.1f}")

        # --- Plain (non-dict) reader/writer for headerless data -----------
        matrix_path = Path(tmp) / "grid.csv"
        with open(matrix_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows([[1, 2, 3], [4, 5, 6]])
        with open(matrix_path, "r", newline="", encoding="utf-8") as f:
            for record in csv.reader(f):
                print("row:", record)   # values are strings: ['1', '2', '3']


if __name__ == "__main__":
    main()
