# Python Intro

A hands-on set of Python tutorials for learning the language from scratch, plus
practical examples for manipulating **files** and **data structures**.

Every file is a standalone, runnable script. Read the comments, run it, then
change things and run it again — that's the fastest way to learn.

## Requirements

- Python 3.10 or newer (developed against 3.14; only the standard library is used)
- A terminal

Check your version:

```bash
python3 --version
```

## Installing Python

If the version check above fails (or shows something older than 3.10), install
Python using the steps for your operating system.

### macOS

**Option A — official installer (simplest):**

1. Go to <https://www.python.org/downloads/macos/> and download the latest
   macOS installer.
2. Open the `.pkg` file and follow the prompts.
3. Verify in a new Terminal window:

   ```bash
   python3 --version
   pip3 --version
   ```

**Option B — Homebrew (nice if you already use it):**

```bash
# Install Homebrew first if you don't have it (see https://brew.sh)
brew install python
python3 --version
```

macOS ships with an old system Python — don't rely on it. Always use `python3`
(not `python`) so you get the version you installed.

### Windows

**Option A — official installer (recommended):**

1. Go to <https://www.python.org/downloads/windows/> and download the latest
   Windows installer (64-bit).
2. Run it and, on the first screen, **tick "Add python.exe to PATH"** before
   clicking *Install Now*. This is the most common thing beginners miss.
3. Open a **new** PowerShell or Command Prompt window and verify:

   ```powershell
   python --version
   pip --version
   ```

**Option B — winget (Windows package manager):**

```powershell
winget install Python.Python.3.12
```

On Windows the command is usually `python` (and `pip`), not `python3`. If
`python` opens the Microsoft Store instead of running, either finish the
official installer above or disable the Store alias under
*Settings → Apps → Advanced app settings → App execution aliases*.

### Editor (optional but recommended)

Any editor works, but [VS Code](https://code.visualstudio.com/) with the
official **Python** extension gives you syntax highlighting, running scripts
with one click, and a debugger. Install VS Code, then add the Python extension
from the Extensions panel.

## Layout

```
python-intro/
├── README.md
├── tutorials/              # Learn the language, in order
│   ├── 01_basics.py            # variables, types, printing, input
│   ├── 02_control_flow.py      # if/elif/else, for, while, match
│   ├── 03_functions.py         # def, args, *args/**kwargs, scope
│   ├── 04_data_structures.py   # list, tuple, dict, set
│   ├── 05_strings.py           # slicing, methods, f-strings, formatting
│   ├── 06_comprehensions.py    # list/dict/set comprehensions, generators
│   ├── 07_classes.py           # classes, dataclasses, methods
│   └── 08_modules_and_errors.py# imports, try/except, custom exceptions
└── examples/
    ├── files/              # Reading & writing files
    │   ├── read_write_text.py
    │   ├── pathlib_example.py
    │   ├── csv_example.py
    │   └── json_example.py
    └── data_structures/    # Working with data
        ├── lists.py
        ├── dicts.py
        ├── sets_and_tuples.py
        ├── collections_module.py
        └── sorting_and_grouping.py
```

## How to run

Run any file directly:

```bash
python3 tutorials/01_basics.py
python3 examples/files/csv_example.py
python3 examples/data_structures/sorting_and_grouping.py
```

The file examples write their sample data into a temporary folder and clean up
after themselves, so they won't clutter your working directory.

## Suggested path

1. Work through `tutorials/` in numeric order.
2. Once you're comfortable, dig into `examples/data_structures/` to get fluent
   with the containers you'll use every day.
3. Finish with `examples/files/` to learn how to read and write real data
   (plain text, CSV, JSON).

## A note on style

These scripts favour clarity over cleverness. They use only the standard
library so there's nothing to install. Comments explain the *why*, not just the
*what*.
