# brute force algorithm - O(n^2) - less memory, more time
def find_duplicates_slow(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j and numbers[i] == numbers[j]:
                return True

    return False

numbers = [10, 13, 90, 21, 69, 22, 79, 90, 65, 55, 35, 49]

result = find_duplicates_slow(numbers)

if result:
    print("Duplicate found(slow)!")

else:
    print("Not found!")