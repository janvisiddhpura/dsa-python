# binary search algorithm
def find_name(names, target):
    left = 0
    right = len(names) - 1

    while left <= right:
        middle = (left + right) // 2

        if names[middle] == target:
            return middle

        elif names[middle] < target:
            left = middle + 1

        else:
            right = middle - 1

    return -1

# array should be sorted
names = ["Alex", "Alice", "Bob", "Harry", "Jack", "John", "Johnson", "Maria", "Peter", "Tom", "Olivia"]

target_name = "Tom"

result = find_name(names, target_name)

if result != -1:
    print("Found at index", result)

else:
    print("Not found!")