# opposite-direction two-pointers: places 2 pointers at the start and end of the sorted array to find two numbers that add up to the target sum.
def find_two_numbers(numbers, target):
    left = 0
    right  = len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]

        if total == target:
            return [numbers[left], numbers[right]]

        elif total > target:
            right = right - 1

        else:
            left = left + 1

    return []

# must be sorted array
numbers = [1, 3, 5, 6, 8, 11, 15, 17, 20, 22, 25]
print(find_two_numbers(numbers, 9))   # [1, 8]
print(find_two_numbers(numbers, 19))  # [8, 11]
print(find_two_numbers(numbers, 30))  # [5, 25]