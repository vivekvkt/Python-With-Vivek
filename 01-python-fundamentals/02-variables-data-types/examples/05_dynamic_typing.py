"""Show that a name can be rebound to objects of different types."""

value = 100
print(value, type(value).__name__)

value = "Python"
print(value, type(value).__name__)
