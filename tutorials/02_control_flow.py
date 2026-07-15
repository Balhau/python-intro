"""
02 — Control flow: making decisions and repeating work.

Run me:
    python3 tutorials/02_control_flow.py

Further reading:
    - Control flow tutorial:      https://docs.python.org/3/tutorial/controlflow.html
    - if statement reference:     https://docs.python.org/3/reference/compound_stmts.html#the-if-statement
    - range():                    https://docs.python.org/3/library/functions.html#func-range
    - enumerate():                https://docs.python.org/3/library/functions.html#enumerate
    - match statements:           https://docs.python.org/3/tutorial/controlflow.html#match-statements
    - PEP 634 (pattern matching): https://peps.python.org/pep-0634/
"""


def classify(temperature: float) -> str:
    """Return a label for a temperature in degrees Celsius."""
    # if / elif / else: the first true branch wins.
    if temperature < 0:
        return "freezing"
    elif temperature < 15:
        return "cold"
    elif temperature < 25:
        return "mild"
    else:
        return "hot"


def main() -> None:
    # --- Conditionals ------------------------------------------------------
    for temp in (-5, 10, 20, 30):
        print(f"{temp}°C is {classify(temp)}")

    # Comparison operators: ==  !=  <  <=  >  >=
    # Boolean operators: and  or  not
    x = 7
    if x > 0 and x % 2 == 1:
        print(f"{x} is a positive odd number")

    # --- for loops ---------------------------------------------------------
    # Iterate over any sequence.
    fruits = ["apple", "banana", "cherry"]
    for fruit in fruits:
        print(f"I like {fruit}")

    # range(start, stop, step) — stop is exclusive.
    for i in range(1, 6):
        print(i, end=" ")   # 1 2 3 4 5
    print()

    # enumerate() gives you the index alongside the value.
    for index, fruit in enumerate(fruits, start=1):
        print(f"{index}. {fruit}")

    # --- while loops -------------------------------------------------------
    countdown = 3
    while countdown > 0:
        print(f"{countdown}...")
        countdown -= 1
    print("liftoff!")

    # --- break and continue -----------------------------------------------
    for n in range(1, 11):
        if n % 2 == 0:
            continue          # skip even numbers
        if n > 7:
            break             # stop entirely once past 7
        print(f"odd: {n}")

    # --- match/case (Python 3.10+) ----------------------------------------
    # A structured alternative to a long if/elif chain.
    for command in ("start", "stop", "pause", "fly"):
        match command:
            case "start":
                print("Starting up")
            case "stop":
                print("Shutting down")
            case "pause" | "wait":     # multiple patterns with |
                print("Pausing")
            case _:                    # _ is the catch-all default
                print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
