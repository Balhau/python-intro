"""
01 — Basics: variables, types, printing, and input.

Run me:
    python3 tutorials/01_basics.py

Further reading:
    - An informal intro (numbers, strings): https://docs.python.org/3/tutorial/introduction.html
    - Built-in types:                        https://docs.python.org/3/library/stdtypes.html
    - print():                               https://docs.python.org/3/library/functions.html#print
    - input():                               https://docs.python.org/3/library/functions.html#input
    - int()/float()/str() and friends:       https://docs.python.org/3/library/functions.html
"""


def main() -> None:
    # --- Variables ---------------------------------------------------------
    # No type declaration needed. A variable is just a name bound to a value.
    name = "Ada"
    age = 36
    height_m = 1.70
    is_learning = True

    # --- Basic types -------------------------------------------------------
    # Use type() to inspect what something is.
    print(type(name))       # <class 'str'>
    print(type(age))        # <class 'int'>
    print(type(height_m))   # <class 'float'>
    print(type(is_learning))  # <class 'bool'>

    # --- Printing ----------------------------------------------------------
    # f-strings (formatted string literals) are the modern way to build text.
    print(f"{name} is {age} years old and {height_m} m tall.")

    # print() takes several values and a customizable separator/end.
    print("a", "b", "c", sep="-")        # a-b-c
    print("no newline here", end=" -> ")
    print("continued on same line")

    # --- Numbers -----------------------------------------------------------
    print(7 + 2)     # 9   addition
    print(7 - 2)     # 5   subtraction
    print(7 * 2)     # 14  multiplication
    print(7 / 2)     # 3.5 true division (always a float)
    print(7 // 2)    # 3   floor division
    print(7 % 2)     # 1   remainder (modulo)
    print(7 ** 2)    # 49  power

    # --- Converting between types (casting) --------------------------------
    quantity_text = "42"
    quantity = int(quantity_text)    # str -> int
    print(quantity + 8)              # 50
    print(str(age) + " years")       # int -> str for concatenation
    print(float("3.14"))             # str -> float

    # --- None: the "no value" value ---------------------------------------
    nothing = None
    print(nothing is None)  # True

    # --- Getting input from the user --------------------------------------
    # input() always returns a string. It's commented out so this script
    # runs without pausing. Uncomment to try it interactively.
    #
    # user_name = input("What's your name? ")
    # print(f"Hello, {user_name}!")


if __name__ == "__main__":
    main()
