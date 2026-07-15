"""
04 — Built-in data structures: list, tuple, dict, set.

Run me:
    python3 tutorials/04_data_structures.py

For deeper, task-focused examples, see examples/data_structures/.

Further reading:
    - Data structures tutorial: https://docs.python.org/3/tutorial/datastructures.html
    - Lists, tuples, ranges:    https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
    - Dicts (mapping type):     https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
    - Sets:                     https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset
"""


def main() -> None:
    # === LIST: ordered, mutable, allows duplicates =========================
    fruits = ["apple", "banana", "cherry"]
    fruits.append("date")            # add to the end
    fruits.insert(0, "apricot")      # add at a position
    fruits.remove("banana")          # remove by value
    print(fruits)
    print(f"first={fruits[0]} last={fruits[-1]}")  # negative index = from end
    print(f"slice={fruits[1:3]}")                  # items 1 and 2
    print(f"count={len(fruits)}")

    # === TUPLE: ordered, IMMUTABLE (can't change after creation) ==========
    # Great for fixed groupings, like coordinates.
    point = (3, 4)
    x, y = point                     # tuple unpacking
    print(f"x={x} y={y}")
    # point[0] = 99  # would raise TypeError — tuples can't be modified.

    # === DICT: key -> value mapping, mutable ==============================
    person = {"name": "Ada", "age": 36}
    person["role"] = "pioneer"       # add / update a key
    print(person["name"])            # look up by key
    print(person.get("email", "n/a"))  # safe lookup with a default
    print(f"keys={list(person.keys())}")
    print(f"values={list(person.values())}")
    for key, value in person.items():   # iterate key/value pairs
        print(f"  {key}: {value}")

    # === SET: unordered, unique values ====================================
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print(f"union={a | b}")          # everything in either
    print(f"intersection={a & b}")   # only in both
    print(f"difference={a - b}")     # in a but not b
    # A quick way to deduplicate a list:
    dupes = [1, 1, 2, 3, 3, 3]
    print(f"unique={sorted(set(dupes))}")

    # === Choosing the right one ==========================================
    # list  -> an ordered collection you'll change (a to-do list)
    # tuple -> a fixed record that shouldn't change (an RGB colour)
    # dict  -> lookups by a meaningful key (a phone book)
    # set   -> membership tests & uniqueness (tags, visited pages)
    print("in set?", 3 in a, 99 in a)


if __name__ == "__main__":
    main()
