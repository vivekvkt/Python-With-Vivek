"""Explore common built-in Python data types."""

values = [
    25,
    19.75,
    3 + 4j,
    True,
    "Python",
    None,
]

for value in values:
    print(f"{value!r:>12} -> {type(value).__name__}")
