"""
Data structures — the `collections` module.

The standard library ships specialised containers that make common tasks
shorter and clearer than rolling your own.

Run me:
    python3 examples/data_structures/collections_module.py

Further reading:
    - collections module: https://docs.python.org/3/library/collections.html
    - Counter:            https://docs.python.org/3/library/collections.html#collections.Counter
    - defaultdict:        https://docs.python.org/3/library/collections.html#collections.defaultdict
    - deque:              https://docs.python.org/3/library/collections.html#collections.deque
    - namedtuple:         https://docs.python.org/3/library/collections.html#collections.namedtuple
"""

from collections import Counter, defaultdict, deque, namedtuple


def main() -> None:
    # === Counter: tally things ============================================
    text = "to be or not to be that is the question to be"
    counts = Counter(text.split())
    print("counts     :", dict(counts))
    print("top 2      :", counts.most_common(2))
    print("count of 'be':", counts["be"])
    # Counters support arithmetic:
    print("combined   :", Counter("aab") + Counter("bcc"))

    # === defaultdict: never worry about missing keys ======================
    # Group words by their length.
    words = ["hi", "bye", "yes", "no", "yeah", "ok"]
    by_len = defaultdict(list)
    for word in words:
        by_len[len(word)].append(word)
    print("by length  :", dict(by_len))

    # === deque: fast appends/pops at BOTH ends ============================
    # Lists are slow to pop(0); deque is O(1) at both ends.
    queue = deque(["a", "b", "c"])
    queue.append("d")         # add to the right
    queue.appendleft("z")     # add to the left
    print("deque      :", queue)
    print("popleft    :", queue.popleft())   # remove from the left
    print("pop        :", queue.pop())        # remove from the right
    print("after      :", queue)

    # A deque with maxlen keeps only the most recent N items (a sliding log).
    recent = deque(maxlen=3)
    for i in range(1, 7):
        recent.append(i)
    print("last 3     :", list(recent))   # [4, 5, 6]

    # === namedtuple: readable, immutable records ==========================
    # Like a tuple, but fields have names instead of positions.
    Point = namedtuple("Point", ["x", "y"])
    p = Point(3, 4)
    print("namedtuple :", p, "->", f"x={p.x}, y={p.y}")


if __name__ == "__main__":
    main()
