# index always starts with 0
marks = [90, 21, 54, 89, 11, 12, 78, 62, 32]

#  1. read elements
# first element
print("First element:", marks[0])
# fifth element
print("Fifth element:", marks[4])
# last element
print("Last element:", marks[-1])

# 2. insert elements
print("Before insertion:", marks)
# at the end: O(1)
marks.append(33)
# at specific position by index: O(n)
marks.insert(3, 70)
print("After insertion:", marks)

# 3. delete elements
print("Before deletion:", marks)
# at the end
marks.pop()
# at specific position by index
marks.pop(4)
print("After deletion:", marks)