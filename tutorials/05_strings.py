"""
05 — Strings: slicing, methods, and formatting.

Run me:
    python3 tutorials/05_strings.py

Further reading:
    - str type & methods:        https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
    - Format specification:      https://docs.python.org/3/library/string.html#format-specification-mini-language
    - f-strings (lexical ref):   https://docs.python.org/3/reference/lexical_analysis.html#f-strings
    - Fancier output formatting: https://docs.python.org/3/tutorial/inputoutput.html#fancier-output-formatting
"""


def main() -> None:
    s = "Hello, World"

    # --- Indexing and slicing ---------------------------------------------
    # Strings are sequences of characters. Same slicing rules as lists.
    print(s[0])       # H       first character
    print(s[-1])      # d       last character
    print(s[0:5])     # Hello   characters 0..4
    print(s[7:])      # World   from index 7 to the end
    print(s[::-1])    # dlroW ,olleH   reversed (step of -1)

    # --- Common methods ---------------------------------------------------
    print(s.lower())            # hello, world
    print(s.upper())            # HELLO, WORLD
    print(s.replace("World", "Python"))
    print("  trim me  ".strip())    # remove surrounding whitespace
    print(s.startswith("Hello"), s.endswith("World"))
    print("World" in s)             # True — substring test
    print(s.find("World"))          # 7  — index of substring, -1 if absent

    # --- Splitting and joining --------------------------------------------
    csv_line = "apple,banana,cherry"
    parts = csv_line.split(",")     # -> ['apple', 'banana', 'cherry']
    print(parts)
    print(" | ".join(parts))        # apple | banana | cherry
    print("line1\nline2\nline3".splitlines())

    # --- f-strings: formatting values into text ---------------------------
    name = "Ada"
    score = 91.2568
    count = 42
    print(f"{name} scored {score:.2f}%")   # two decimal places -> 91.26%
    print(f"{count:>6}")   # right-align in 6 columns:  "    42"
    print(f"{count:<6}|")  # left-align:                "42    |"
    print(f"{count:06}")   # zero-pad to width 6:       "000042"
    print(f"{1_234_567:,}")  # thousands separator -> 1,234,567
    print(f"{0.25:.1%}")     # as a percentage -> 25.0%

    # --- Multi-line strings -----------------------------------------------
    poem = """\
Roses are red,
Violets are blue,
Python is fun,
And so are you."""
    print(poem)


if __name__ == "__main__":
    main()
