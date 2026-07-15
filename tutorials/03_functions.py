"""
03 — Functions: reusable, named blocks of behaviour.

Run me:
    python3 tutorials/03_functions.py

Further reading:
    - Defining functions:          https://docs.python.org/3/tutorial/controlflow.html#defining-functions
    - Default args, *args/**kwargs: https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions
    - Lambdas:                     https://docs.python.org/3/reference/expressions.html#lambda
    - Type hints (typing):         https://docs.python.org/3/library/typing.html
    - PEP 8 style guide:           https://peps.python.org/pep-0008/
"""


# --- A simple function with a type hint and a return value ----------------
def greet(name: str) -> str:
    """Return a greeting. The text in triple quotes is the docstring."""
    return f"Hello, {name}!"


# --- Default argument values ----------------------------------------------
def power(base: float, exponent: float = 2) -> float:
    """Raise base to exponent. exponent defaults to 2 (squaring)."""
    return base ** exponent


# --- Multiple return values (really: returning a tuple) -------------------
def min_max(numbers: list[int]) -> tuple[int, int]:
    return min(numbers), max(numbers)


# --- *args and **kwargs: accept any number of arguments -------------------
def describe(*args, **kwargs) -> None:
    # args is a tuple of positional arguments.
    print("positional:", args)
    # kwargs is a dict of keyword arguments.
    print("keyword:", kwargs)


# --- Scope: local vs. global ----------------------------------------------
counter = 0  # module-level (global) variable


def increment() -> None:
    global counter          # needed to reassign a global from inside a function
    counter += 1


def main() -> None:
    # Calling by position:
    print(greet("Grace"))

    # Default arguments:
    print(power(5))          # 25 (exponent defaults to 2)
    print(power(2, 10))      # 1024

    # Calling by keyword makes intent explicit and order-independent:
    print(power(exponent=3, base=2))  # 8

    # Unpacking multiple return values:
    low, high = min_max([4, 9, 1, 7])
    print(f"low={low} high={high}")

    # Variadic arguments:
    describe(1, 2, 3, name="Ada", role="pioneer")

    # Global mutation:
    increment()
    increment()
    print(f"counter is now {counter}")

    # Functions are first-class values: assign them, pass them around.
    operation = power
    print(operation(3))      # 9

    # A lambda is a tiny anonymous function; handy for short callbacks.
    numbers = [3, 1, 4, 1, 5, 9, 2, 6]
    print(sorted(numbers, key=lambda n: -n))  # sort descending


if __name__ == "__main__":
    main()
