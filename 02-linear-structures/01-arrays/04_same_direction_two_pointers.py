# same direction two pointers: places 2 pointers at the start of the sorted array to remove duplicates in place and return the new length of the array.
def same_direction_two_pointers(names):
    left = 0
    for right in range(1, len(names)):
        if names[right] != names[left]:
            left = left + 1
            names[left] = names[right]

    return left + 1

# must be sorted array
names = ["Alice", "Alice", "Bob", "Bob", "Charlie", "Charlie", "David"]
count = same_direction_two_pointers(names)
print(names[:count])

"""
logic:
same name = right move, left stays, list as it is
different name = left move, copy right name and put it to the left new spot, right move

O(n) time complexity, O(1) space complexity
"""