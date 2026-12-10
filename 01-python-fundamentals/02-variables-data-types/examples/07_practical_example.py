"""Build and display a simple student profile."""

name = input("Enter student name: ").strip()
age_text = input("Enter student age: ").strip()

try:
    age = int(age_text)
except ValueError:
    print("Please enter age as a whole number.")
else:
    student = {
        "name": name,
        "age": age,
        "is_adult": age >= 18,
    }
    print("Student profile:", student)
