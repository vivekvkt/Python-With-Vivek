# Python Cheatsheet

A quick-reference page to expand during the course.

## Running Python
```bash
python --version
python script.py
```

## Common built-ins
`print()`, `input()`, `len()`, `type()`, `isinstance()`, `range()`, `enumerate()`, `zip()`, `sum()`, `min()`, `max()`, `sorted()`

## Collections
- List: `[]`
- Tuple: `()`
- Set: `{1, 2}`
- Dictionary: `{"key": "value"}`

## Function
```python
def greet(name: str) -> str:
    return f"Hello, {name}"
```

## Exception handling
```python
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(result)
finally:
    print("Finished")
```

## File handling
```python
from pathlib import Path

path = Path("notes.txt")
path.write_text("Hello", encoding="utf-8")
print(path.read_text(encoding="utf-8"))
```
