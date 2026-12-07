# leetcode example(49): Group Anagrams:
# An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.
 
from collections import defaultdict

def group_anagrams(strs):
    
    anagram_map = defaultdict(list)

    result = []

    for s in strs:
        # sort the string
        sorted_str = tuple(sorted(s))
        anagram_map[sorted_str].append(s)

    for values in anagram_map.values():
        result.append(values)

    return result

strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
print("Input1:", strs1)
print("Output1:", group_anagrams(strs1))

strs2 = ["pet", "tap", "pat", "top", "pot", "opt"]
print("\nInput2:", strs2)
print("Output2:", group_anagrams(strs2))