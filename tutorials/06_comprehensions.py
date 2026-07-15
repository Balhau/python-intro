"""
06 — Comprehensions and generators: concise ways to build collections.

Run me:
    python3 tutorials/06_comprehensions.py

Further reading:
    - List comprehensions:       https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions
    - Nested comprehensions:     https://docs.python.org/3/tutorial/datastructures.html#nested-list-comprehensions
    - Generator expressions:     https://docs.python.org/3/reference/expressions.html#generator-expressions
    - yield / generators:        https://docs.python.org/3/reference/expressions.html#yield-expressions
    - Functional HOWTO:          https://docs.python.org/3/howto/functional.html
"""


def main() -> None:
    numbers = list(range(1, 11))  # [1, 2, ..., 10]

    # --- List comprehension ------------------------------------------------
    # Read as: "n squared, for each n in numbers".
    squares = [n * n for n in numbers]
    print(squares)

    # The long-hand equivalent, for comparison:
    squares_longhand = []
    for n in numbers:
        squares_longhand.append(n * n)
    assert squares == squares_longhand

    # --- With a condition (filter) ----------------------------------------
    evens = [n for n in numbers if n % 2 == 0]
    print(evens)

    # --- With a transform + condition -------------------------------------
    labels = [f"{n}:odd" if n % 2 else f"{n}:even" for n in numbers]
    print(labels)

    # --- Dict comprehension ------------------------------------------------
    square_map = {n: n * n for n in range(1, 6)}
    print(square_map)   # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

    # --- Set comprehension -------------------------------------------------
    words = ["hi", "HI", "Hello", "hello", "hey"]
    distinct_lower = {w.lower() for w in words}
    print(distinct_lower)   # {'hi', 'hello', 'hey'}

    # --- Nested comprehension: flatten a matrix ---------------------------
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    flat = [value for row in matrix for value in row]
    print(flat)   # [1, 2, 3, 4, 5, 6, 7, 8, 9]

    # --- Generators: lazy, memory-efficient sequences ---------------------
    # A generator expression uses parentheses. It computes values on demand
    # instead of building the whole list in memory at once.
    total = sum(n * n for n in range(1, 1_000_001))
    print(f"sum of first million squares = {total}")

    # A generator function uses `yield` to produce values one at a time.
    def countdown(start: int):
        while start > 0:
            yield start
            start -= 1

    print(list(countdown(5)))   # [5, 4, 3, 2, 1]


if __name__ == "__main__":
    main()
