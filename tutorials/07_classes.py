"""
07 — Classes: bundling data and behaviour together.

Run me:
    python3 tutorials/07_classes.py

Further reading:
    - Classes tutorial:      https://docs.python.org/3/tutorial/classes.html
    - dataclasses:           https://docs.python.org/3/library/dataclasses.html
    - Special methods (dunder): https://docs.python.org/3/reference/datamodel.html#special-method-names
    - __repr__ vs __str__:   https://docs.python.org/3/reference/datamodel.html#object.__repr__
    - PEP 557 (dataclasses): https://peps.python.org/pep-0557/
"""

from dataclasses import dataclass, field


# --- A plain class ---------------------------------------------------------
class BankAccount:
    """A minimal bank account. Demonstrates __init__, methods, and state."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        # `self` refers to the specific instance being created.
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount

    # __repr__ controls how the object prints — very useful when debugging.
    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self.balance})"


# --- A dataclass: less boilerplate for data-holding classes ---------------
# @dataclass auto-generates __init__, __repr__, __eq__, and more.
@dataclass
class Point:
    x: float
    y: float

    def distance_to(self, other: "Point") -> float:
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5


@dataclass
class Cart:
    # Use default_factory for mutable defaults like lists — never `= []`.
    items: list[str] = field(default_factory=list)

    def add(self, item: str) -> None:
        self.items.append(item)


def main() -> None:
    # Using the plain class:
    account = BankAccount("Ada", 100.0)
    account.deposit(50)
    account.withdraw(30)
    print(account)                 # BankAccount(owner='Ada', balance=120.0)

    # Using the dataclass:
    a = Point(0, 0)
    b = Point(3, 4)
    print(f"distance = {a.distance_to(b)}")  # 5.0
    print(a)                                 # Point(x=0, y=0)  (free __repr__)
    print(Point(1, 2) == Point(1, 2))        # True            (free __eq__)

    cart = Cart()
    cart.add("apple")
    cart.add("bread")
    print(cart)                              # Cart(items=['apple', 'bread'])


if __name__ == "__main__":
    main()
