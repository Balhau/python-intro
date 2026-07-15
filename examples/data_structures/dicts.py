"""
Data structures — dictionaries in depth.

Dicts map keys to values with fast lookup. They're everywhere: records,
counters, caches, configuration, grouping.

Run me:
    python3 examples/data_structures/dicts.py

Further reading:
    - Dictionaries tutorial: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
    - dict type & methods:   https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
    - defaultdict:           https://docs.python.org/3/library/collections.html#collections.defaultdict
    - dict.setdefault:       https://docs.python.org/3/library/stdtypes.html#dict.setdefault
"""

from collections import defaultdict


def main() -> None:
    inventory = {"apples": 30, "bananas": 12, "cherries": 5}

    # --- Access, add, update, delete --------------------------------------
    print(inventory["apples"])              # 30 (KeyError if missing)
    print(inventory.get("pears", 0))        # 0  (safe default, no error)
    inventory["pears"] = 8                   # add a new key
    inventory["apples"] += 5                 # update an existing key
    del inventory["cherries"]                # remove a key
    print(inventory)

    # --- Iterating --------------------------------------------------------
    for fruit, qty in inventory.items():
        print(f"  {fruit}: {qty}")
    print("keys  :", list(inventory.keys()))
    print("values:", list(inventory.values()))

    # --- setdefault: get-or-initialise in one step ------------------------
    prefs = {}
    prefs.setdefault("colors", []).append("red")
    prefs.setdefault("colors", []).append("blue")
    print(prefs)   # {'colors': ['red', 'blue']}

    # --- Merging dicts ----------------------------------------------------
    defaults = {"theme": "light", "font": "sans"}
    overrides = {"theme": "dark"}
    merged = {**defaults, **overrides}       # later keys win
    print(merged)                            # {'theme': 'dark', 'font': 'sans'}
    # Python 3.9+ also supports the | operator:
    print(defaults | overrides)

    # --- Counting with a dict (the manual way) ----------------------------
    text = "the quick brown fox the lazy dog the end"
    counts: dict[str, int] = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    print(counts)

    # --- Grouping with defaultdict ----------------------------------------
    # defaultdict auto-creates a value (here, an empty list) for new keys.
    people = ["Ada", "Alan", "Grace", "Guido", "Ada"]
    by_initial = defaultdict(list)
    for name in people:
        by_initial[name[0]].append(name)
    print(dict(by_initial))   # {'A': ['Ada', 'Alan', 'Ada'], 'G': [...]}

    # --- Sorting a dict by value ------------------------------------------
    ranked = dict(sorted(counts.items(), key=lambda kv: kv[1], reverse=True))
    print("most common first:", ranked)


if __name__ == "__main__":
    main()
