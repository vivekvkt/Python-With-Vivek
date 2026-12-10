# Basic Exercise Solutions

## 1. Student details

```python
name = "Rahul"
age = 21
percentage = 85.5
is_enrolled = True
print(name, age, percentage, is_enrolled)
```

## 2. Swap two values

```python
a, b = 10, 20
a, b = b, a
print(a, b)
```

## 3. Create different data types

```python
values = [100, 20.5, 2 + 3j, True, "Python", None]
for value in values:
    print(value, type(value).__name__)
```

## 4. Read name and age

```python
name = input("Name: ")
age = int(input("Age: "))
print(f"{name} is {age} years old.")
```

## 5. Convert and add

```python
number = int("500")
print(number + 100)
```

## 6. Dynamic typing

```python
value = 100
print(type(value))
value = "Hello"
print(type(value))
```

## 7. Type check

```python
value = 100
print(isinstance(value, int))
```

## 8. Mutable list

```python
items = [10, 20]
items.append(30)
print(items)
```

## 9. String immutability

```python
word = "Python"
# word[0] = "J"  # Raises TypeError
word = "J" + word[1:]
print(word)
```

## 10. Employee profile

```python
employee = {
    "name": "Amit",
    "age": 28,
    "salary": 45000.50,
    "is_active": True,
}
print(employee)
```
