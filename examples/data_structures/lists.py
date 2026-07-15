"""
Data structures — lists in depth.

Lists are ordered, mutable sequences. This file covers the operations you'll
reach for constantly.

Run me:
    python3 examples/data_structures/lists.py

Further reading:
    - More on lists:   https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
    - list type:       https://docs.python.org/3/library/stdtypes.html#lists
    - Sorting HOWTO:   https://docs.python.org/3/howto/sorting.html
    - map/filter:      https://docs.python.org/3/library/functions.html#map
"""


def main() -> None:
    nums = [5, 3, 8, 1, 9, 2]

    # --- Adding and removing ----------------------------------------------
    nums.append(7)          # add one item to the end
    nums.extend([4, 6])     # add many items
    nums.insert(0, 0)       # insert at index
    popped = nums.pop()     # remove & return the last item
    print(f"popped {popped} -> {nums}")
    nums.remove(0)          # remove first matching value
    print(nums)

    # --- Slicing (works like strings) -------------------------------------
    print(f"first three : {nums[:3]}")
    print(f"last two    : {nums[-2:]}")
    print(f"every other : {nums[::2]}")
    print(f"reversed    : {nums[::-1]}")

    # --- Sorting ----------------------------------------------------------
    # sorted() returns a NEW list; .sort() sorts in place.
    print(f"sorted asc  : {sorted(nums)}")
    print(f"sorted desc : {sorted(nums, reverse=True)}")

    words = ["banana", "Apple", "cherry", "date"]
    print(f"by length   : {sorted(words, key=len)}")
    print(f"alphabetical: {sorted(words, key=str.lower)}")

    # --- Aggregations -----------------------------------------------------
    print(f"sum={sum(nums)} min={min(nums)} max={max(nums)} len={len(nums)}")

    # --- Searching --------------------------------------------------------
    print(f"8 in list?  : {8 in nums}")
    print(f"index of 8  : {nums.index(8)}")
    print(f"count of 3  : {nums.count(3)}")

    # --- Copying (a common gotcha) ----------------------------------------
    # Assignment does NOT copy — both names point to the same list.
    a = [1, 2, 3]
    b = a
    b.append(99)
    print(f"aliased: a={a} b={b}  (both changed!)")
    # Make an independent copy with list(), a[:], or .copy().
    c = a.copy()
    c.append(0)
    print(f"copied : a={a} c={c}  (a unchanged)")

    # --- Building lists functionally --------------------------------------
    squares = [n * n for n in range(1, 6)]         # comprehension
    evens = list(filter(lambda n: n % 2 == 0, range(10)))
    doubled = list(map(lambda n: n * 2, range(5)))
    print(f"squares={squares} evens={evens} doubled={doubled}")


if __name__ == "__main__":
    main()
