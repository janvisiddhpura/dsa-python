## *DSA (Data Structures & Algorithms):*
- It is the way of organizing data so that some specific operation like search, insert, update, or delete can be performed easily.

### *A. Linear Data Structure:*

#### *1. Array / List:*

- index always starts with 0(zero)
- read, add, remove is supported
- if add element to end: O(1)
- for specific position: O(n)

### *B. Non-linear Data Structure:*

#### *1. Hash Map:*
- A hash map is a data structure that stores key-value pairs and allows fast access, insertion and deletion of values using keys.
- Each unique key maps to exactly one value can be of any object type.
- e.g., CGPA connected to each unique student IDs, capital city for all countries.
- Instead of searching through all the elements, a hashmap jumps straight to the value using a hash function.
- A **hash function** is a mathematical operation that converts a key into a number. This number determines where the value is stored in memory.
- **Collison** might occurs when hash function tries to assign the value to the already used key.
- Key must be an **immutable** data type e.g., `int`, `float`, `complex`, `bool`, `str`, `tuple`, `frozenset`, `bytes`, `range`.
- Few **benefits** includes:
    - Custom keys are easier to work with
    - It allows searh in O(1), whereas arrays/linked lists are U(n)

- **Syntax:**
```python
exampel1 = {}
# OR
example2 = dict()
```

- **Example of adding data:**
```python
# initialization of hash map
city_map = {}

# values list
cities = ["New Delhi", "Kashi", "Vrindavan", "Ayodhya"]

# key initialization
city_map["India"] = []

# value assignment
city_map["India"] += cities
```

> [!IMPORTANT]
> All keys need to be initialized in **Dictionary**.

> [!TIP]
> All keys are already initialized in **DefaultDict**

```python
from collections import defaultdict

city_map = defaultdict(list)

cities = ["New Delhi", "Kashi", "Vrindavan", "Ayodhya"] += cities
```

- **Retrieving Data:**
- There are 3 methods can used to retrieve the data from the hashmap: 
    - hashmap.keys()
    - hashmap.values()
    - hashmap.items()

- **Example:**
```python
{"India": ["New Delhi", "Kashi", "Vrindavan", "Ayodhya"], "USA": ["New York", "Washington", "Austin"], "Canada": ["Toronto", "Vancouver", "Calgary"]}

city_list = city_map.values()
```