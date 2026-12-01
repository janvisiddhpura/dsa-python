# space-time tradeoff algorithm - more memory, less time
def has_duplicates_fast(numbers):
    seen = set()

    for number in numbers:
        if number in seen:
            return True
        seen.add(number)

    return False

numbers = [10, 13, 90, 21, 69, 22, 79, 90, 65, 55, 35, 49]

result = has_duplicates_fast(numbers)

if result:
    print("Duplicate found(fast)!")

else:
    print("Not found!")