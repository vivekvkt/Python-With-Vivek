"""Compare mutation of a list with rebinding a string name."""

numbers = [10, 20]
alias = numbers
alias.append(30)
print("Original list after alias mutation:", numbers)

word = "Python"
word = "J" + word[1:]
print("New string:", word)
