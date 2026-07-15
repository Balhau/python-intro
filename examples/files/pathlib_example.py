"""
Files — working with paths using pathlib.

`pathlib.Path` is the modern, cross-platform way to build paths, inspect
files, and read/write small files. Prefer it over string concatenation and
os.path.

Run me:
    python3 examples/files/pathlib_example.py

Further reading:
    - pathlib:            https://docs.python.org/3/library/pathlib.html
    - Basic use guide:    https://docs.python.org/3/library/pathlib.html#basic-use
    - os.path (older API): https://docs.python.org/3/library/os.path.html
    - PEP 428 (pathlib):  https://peps.python.org/pep-0428/
"""

import tempfile
from pathlib import Path


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)

        # --- Building paths with the / operator ---------------------------
        # This works on every OS — no manual "/" or "\\" juggling.
        data_dir = base / "data" / "reports"
        data_dir.mkdir(parents=True, exist_ok=True)  # create intermediate dirs
        report = data_dir / "q1.txt"

        # --- Quick read/write helpers -------------------------------------
        # write_text / read_text open, do the I/O, and close in one call.
        report.write_text("revenue: 1000\ncosts: 400\n", encoding="utf-8")
        print(report.read_text(encoding="utf-8"))

        # --- Inspecting a path --------------------------------------------
        print(f"name       = {report.name}")        # q1.txt
        print(f"stem       = {report.stem}")        # q1
        print(f"suffix     = {report.suffix}")      # .txt
        print(f"parent     = {report.parent}")      # .../data/reports
        print(f"exists     = {report.exists()}")    # True
        print(f"is_file    = {report.is_file()}")   # True
        print(f"size bytes = {report.stat().st_size}")

        # --- Creating a few more files to search over ---------------------
        (data_dir / "q2.txt").write_text("revenue: 1200\n", encoding="utf-8")
        (data_dir / "summary.md").write_text("# Summary\n", encoding="utf-8")

        # --- Listing and globbing -----------------------------------------
        print("all entries:")
        for entry in sorted(data_dir.iterdir()):
            print(f"  {entry.name}")

        print("only .txt files:")
        for txt in sorted(data_dir.glob("*.txt")):
            print(f"  {txt.name}")

        # rglob searches recursively from a directory.
        print("all files under base:")
        for f in sorted(base.rglob("*")):
            if f.is_file():
                print(f"  {f.relative_to(base)}")


if __name__ == "__main__":
    main()
