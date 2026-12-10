# Variables and Data Types in Python

## 1. Variables and objects

A variable is a name that refers to an object. Python does not require a separate declaration statement.

```python
student_name = "Rahul"
student_age = 21
percentage = 87.5
is_enrolled = True
```

Assignment binds a name to an object. Reassigning a name makes it refer to another object.

## 2. Naming rules and conventions

- A name starts with a letter or underscore.
- It cannot start with a digit.
- It cannot contain spaces.
- Names are case-sensitive.
- A Python keyword cannot be used as a variable name.
- Use `snake_case` for ordinary variable names.

```python
student_name = "Asha"
_total_marks = 450
```

## 3. Common built-in data types

| Type | Example | Purpose |
|---|---|---|
| `int` | `42` | Whole numbers |
| `float` | `3.14` | Floating-point numbers |
| `complex` | `2 + 3j` | Complex numbers |
| `bool` | `True` | Truth values |
| `str` | `"Python"` | Text |
| `NoneType` | `None` | Absence of a value |

Python also provides collection types such as `list`, `tuple`, `set` and `dict`; these are covered in the data structures module.

## 4. Type checking

`type(value)` returns the object's type. `isinstance(value, SomeType)` checks whether an object is an instance of a type (including subclasses).

```python
age = 21
print(type(age))
print(isinstance(age, int))
```

## 5. Type conversion

Explicit conversion creates or obtains a value of another type when conversion is supported.

```python
age_text = "21"
age_number = int(age_text)
price = float("19.95")
message = str(100)
```

Invalid conversions can raise exceptions:

```python
# int("hello")  # ValueError
```

`bool()` follows truth-value rules: zero, empty containers, empty strings and `None` are false; most other objects are true.

## 6. Dynamic typing

Python is dynamically typed: names are not permanently declared with one type. A name can be rebound to an object of a different type.

```python
value = 100
print(type(value))  # int

value = "Python"
print(type(value))  # str
```

## 7. Mutable and immutable objects

Mutable objects can be changed after creation. Examples include lists, dictionaries and sets.

Immutable objects cannot be changed in place. Examples include integers, floats, booleans, strings and tuples (though a tuple can contain a mutable object).

```python
numbers = [10, 20]
numbers.append(30)  # changes the list

text = "Python"
text = text + " 3"  # creates a new string and rebinds text
```

Two names can refer to the same mutable object:

```python
first = [1, 2]
second = first
second.append(3)
print(first)  # [1, 2, 3]
```

Use `first.copy()` for a shallow copy when appropriate. Nested mutable objects require care.

## 8. Key takeaways

- Variables are names bound to objects.
- Python has built-in numeric, text, Boolean and null-value types.
- Use `type()` and `isinstance()` to inspect values.
- Conversions may fail and should be validated where input is untrusted.
- Understand object mutability and shared references to avoid surprising changes.
