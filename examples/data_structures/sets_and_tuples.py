"""
Data structures — sets and tuples.

Sets: unordered collections of unique items. Fast membership tests and
set algebra (union, intersection, ...).

Tuples: ordered, immutable sequences. Great for fixed records and as dict
keys (they're hashable, unlike lists).

Run me:
    python3 examples/data_structures/sets_and_tuples.py

Further reading:
    - Sets tutorial:       https://docs.python.org/3/tutorial/datastructures.html#sets
    - set / frozenset:     https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset
    - Tuples & sequences:  https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences
    - tuple type:          https://docs.python.org/3/library/stdtypes.html#tuples
"""


def main() -> None:
    # === SETS =============================================================
    visited = {"home", "about", "home", "contact"}
    print(f"unique pages: {visited}")   # duplicate 'home' collapsed

    visited.add("pricing")
    visited.discard("about")            # discard: no error if missing
    print(f"membership: {'home' in visited}")

    frontend = {"html", "css", "js", "react"}
    required = {"js", "react", "testing"}
    print(f"union        : {frontend | required}")   # all skills
    print(f"intersection : {frontend & required}")   # skills in both
    print(f"only frontend: {frontend - required}")   # in frontend, not required
    print(f"symmetric    : {frontend ^ required}")   # in exactly one
    is_subset = {"js", "react"} <= frontend          # <= tests "subset of"
    print(f"subset?      : {is_subset}")

    # Classic use: deduplicate while checking membership efficiently.
    ids = [1, 2, 2, 3, 3, 3, 4]
    print(f"distinct ids : {sorted(set(ids))}")

    # === TUPLES ===========================================================
    # Immutable: once created, contents can't change.
    rgb = (255, 128, 0)
    r, g, b = rgb                        # unpacking
    print(f"r={r} g={g} b={b}")

    # A single-element tuple needs a trailing comma:
    one = (42,)
    print(f"single tuple: {one}, type={type(one).__name__}")

    # Tuples can be dict keys (lists cannot) — handy for grids/coordinates.
    board = {(0, 0): "X", (1, 1): "O", (2, 0): "X"}
    print(f"cell (1,1) = {board[(1, 1)]}")

    # Swapping values via tuple packing/unpacking — no temp variable:
    x, y = 1, 2
    x, y = y, x
    print(f"after swap: x={x} y={y}")

    # namedtuple-like access is nicer with dataclasses (see tutorials/07),
    # but plain tuples are perfect for lightweight, throwaway groupings.
    def divmod_pair(a: int, b: int) -> tuple[int, int]:
        return a // b, a % b

    quotient, remainder = divmod_pair(17, 5)
    print(f"17 / 5 -> quotient={quotient} remainder={remainder}")


if __name__ == "__main__":
    main()
