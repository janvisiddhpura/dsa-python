# frequency counting: to count the frequency of each element in a list using a dictionary
# if there is a need of sorted dictionary then can use sorted() function to sort the dictionary by keys or values.

# method1: using dictionary = it takes O(n) time complexity and O(n) space complexity
print("Method1: Using dictionary")
def frequency_counting_dict(lst):
    freq_map = dict()
    for i in range(0, len(lst)): 
        if lst[i] in freq_map:
            freq_map[lst[i]] += 1
        else:
            freq_map[lst[i]] = 1
    return freq_map

list1 = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
print("\nInput:", list1)
print("Output:", frequency_counting_dict(list1))

list2 = ['a', 'b', 'c', 'a', 'b', 'a']
print("\nInput:", list2)
print("Output:", frequency_counting_dict(list2))

list3 = ["Python", "Java", "C++", "Python", "Java"]
print("\nInput:", list3)
print("Output:", frequency_counting_dict(list3))

# method2: using hashmap.get = it takes O(n) time complexity and O(n) space complexity
print("\nMethod2: Using hashmap.get")
def frequency_counting_hashmap(lst):
    hash_map = {}
    n = len(lst)
    for i in range(0, n):
        hash_map[lst[i]] = hash_map.get(lst[i], 0) + 1
    return hash_map

list11 = [12, 34, 56, 12, 34, 78, 90, 12]
print("\nInput:", list11)
print("Output:", frequency_counting_hashmap(list11))

list12 = ['h', 'e', 'l', 'l', 'o', 'h']
print("\nInput:", list12)
print("Output:", frequency_counting_hashmap(list12))

list13 = ["Apple", "Banana", "Orange", "Apple", "Banana"]
print("\nInput:", list13)
print("Output:", frequency_counting_hashmap(list13))

# method3: using collections.Counter = it takes O(n) time complexity and O(n) space complexity
print("\nMethod3: Using collections.Counter")
from collections import Counter
def frequency_counting_counter(lst):    
    return dict(Counter(lst))

list21 = [90, 78, 56, 34, 12, 90, 78, 56, 34, 12]
print("\nInput:", list21)
print("Output:", frequency_counting_counter(list21))

list22 = ['m', 'a', 'n', 'g', 'o', 'm', 'a', 'n', 'g', 'o']
print("\nInput:", list22)
print("Output:", frequency_counting_counter(list22))

list23 = ["Red", "Green", "Blue", "Red", "Green", "Red"]
print("\nInput:", list23)
print("Output:", frequency_counting_counter(list23))