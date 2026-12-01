marks = [90, 21, 54, 89, 11, 12, 78, 62, 32]

print("Traversing the array:")
# basic traversal
print("Using for loop:")
for mark in marks:
    print(mark)

# traversal using index
print("\nTraversal using index:")
for i in range(len(marks)):
    print(f"Element at index {i}:", marks[i])

