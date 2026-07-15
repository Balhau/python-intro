"""
Files — reading and writing JSON.

JSON is the standard format for config files and web APIs. The `json` module
converts between Python objects and JSON text.

    Python            JSON
    ------            ----
    dict          ->  object
    list/tuple    ->  array
    str           ->  string
    int/float     ->  number
    True/False    ->  true/false
    None          ->  null

Run me:
    python3 examples/files/json_example.py

Further reading:
    - json module:        https://docs.python.org/3/library/json.html
    - dump/load & dumps/loads: https://docs.python.org/3/library/json.html#basic-usage
    - The JSON format:    https://www.json.org/
"""

import json
import tempfile
from pathlib import Path


def main() -> None:
    data = {
        "project": "python-intro",
        "version": 1,
        "topics": ["basics", "files", "data structures"],
        "published": True,
        "maintainer": {"name": "Ada", "active": True},
    }

    # --- In-memory conversion (strings, no files) -------------------------
    # dumps = "dump to string", loads = "load from string".
    text = json.dumps(data, indent=2)   # indent=2 makes it human-readable
    print("=== serialized ===")
    print(text)

    restored = json.loads(text)
    print("round-trips equal:", restored == data)

    # --- Reading and writing files ------------------------------------
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "config.json"

        # dump = write to a file object.
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

        # load = read from a file object.
        with open(path, "r", encoding="utf-8") as f:
            loaded = json.load(f)

        print("=== read back ===")
        print(f"project  = {loaded['project']}")
        print(f"topics   = {loaded['topics']}")
        print(f"maintainer name = {loaded['maintainer']['name']}")

        # --- Modify and save again ----------------------------------------
        loaded["version"] += 1
        loaded["topics"].append("json")
        path.write_text(json.dumps(loaded, indent=2), encoding="utf-8")
        print(f"updated version = {json.loads(path.read_text())['version']}")


if __name__ == "__main__":
    main()
