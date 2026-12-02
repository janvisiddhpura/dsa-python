marks = [90, 21, 54, 89, 11, 12, 78, 62, 32]

print("== Traversing the array ==")
# basic traversal
print("\nUsing for loop:")
for mark in marks:
    print(mark, end = " ")

# traversal using index
print("\n\nTraversal using index:")
for i in range(len(marks)):
    print(f"Element at index {i}:", marks[i])

# reverse traversal
# using reversed() function
print("\nReverse traversal using reversed():")
for mark in reversed(marks):
    print(mark, end = " ")
# using slicing
print("\nReverse traversal using slicing:")
for mark in marks[::-1]:
    print(mark, end = " ")
# using range() function
print("\nReverse traversal using range():")
for i in range(len(marks)-1, -1, -1):
    print(f"Element at index {i}:", marks[i])