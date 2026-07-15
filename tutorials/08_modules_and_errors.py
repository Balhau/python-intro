"""
08 — Modules and error handling.

Run me:
    python3 tutorials/08_modules_and_errors.py

Further reading:
    - Modules tutorial:      https://docs.python.org/3/tutorial/modules.html
    - Errors and exceptions: https://docs.python.org/3/tutorial/errors.html
    - Built-in exceptions:   https://docs.python.org/3/library/exceptions.html
    - The standard library:  https://docs.python.org/3/library/index.html
    - math / random / statistics:
        https://docs.python.org/3/library/math.html
        https://docs.python.org/3/library/random.html
        https://docs.python.org/3/library/statistics.html
"""

# --- Importing from the standard library ----------------------------------
# Three common import styles:
import math                      # whole module -> use as math.sqrt
import random as rnd            # aliased      -> use as rnd.randint
from statistics import mean      # single name  -> use directly


def safe_divide(a: float, b: float) -> float | None:
    """Divide a by b, returning None instead of crashing on divide-by-zero."""
    try:
        result = a / b
    except ZeroDivisionError:
        print("  cannot divide by zero")
        return None
    else:
        # Runs only if no exception was raised.
        return result
    finally:
        # Always runs — cleanup goes here.
        print("  (division attempt finished)")


# --- Defining your own exception type -------------------------------------
class WithdrawalError(Exception):
    """Raised when a withdrawal can't be completed."""


def withdraw(balance: float, amount: float) -> float:
    if amount > balance:
        raise WithdrawalError(f"cannot withdraw {amount} from {balance}")
    return balance - amount


def main() -> None:
    # --- Using imported modules -------------------------------------------
    print(f"sqrt(16) = {math.sqrt(16)}")
    print(f"pi = {math.pi:.5f}")
    print(f"a dice roll: {rnd.randint(1, 6)}")
    print(f"mean = {mean([2, 4, 6, 8])}")

    # --- Handling errors gracefully ---------------------------------------
    print(f"10 / 2 = {safe_divide(10, 2)}")
    print(f"10 / 0 = {safe_divide(10, 0)}")

    # --- Catching multiple, specific exceptions ---------------------------
    for value in ["42", "oops", "3.14"]:
        try:
            number = int(value)
        except ValueError:
            print(f"  {value!r} is not a whole number")
        else:
            print(f"  parsed {number}")

    # --- Raising and catching a custom exception --------------------------
    try:
        withdraw(balance=100, amount=250)
    except WithdrawalError as exc:
        # `exc` holds the exception object and its message.
        print(f"  handled: {exc}")


if __name__ == "__main__":
    main()
