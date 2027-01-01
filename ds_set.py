# ================================================================
# Set
#
# - A Hash Set is a data structure that stores unique elements
#   using a hash table and provides fast insertion, deletion 
#   and searching. In Python, a hash set is implemented 
#   using the built-in Set. 
#
# - Set contain unique values
# - Set is unordered collection
# - Set is mutable
# - Supports fast membership checking
# - Doesn't support indexing
# - Set methods: https://drive.google.com/file/d/1keYQUhVDbqEhM5rkqVor9zT3gJ34WjeY/view?usp=sharing
# ================================================================

# How to create set:
# - Use set()
# - Use {} - It must contain value or else it is consider a dictionary

s = set()
print(s)  # set()

# Duplicate elements are ignored.
languages = {'c', 'rust', 'python', 'java', 'python'}
print(languages)  # {'java', 'c', 'rust', 'python'}

# ================================================================

# add() - Adds a single element.
nums = {1, 2, 3}
nums.add(4)
print(nums)  # {1, 2, 3, 4}

# ================================================================

# update() - Adds multiple elements (iterable).
nums = {1, 2, 3}
nums.update({4, 5, 6})
print(nums)  # {1, 2, 3, 4, 5, 6}

# ================================================================

# remove() - Removes specific element, raises error if not found.
languages = {'c', 'rust', 'python', 'java'}
languages.remove('rust')
print(languages)  # {'python', 'c', 'java'}

# discard() - Removes element if present, does nothing if not.
languages = {'c', 'rust', 'python', 'java'}
languages.discard('javascript')
print(languages)  # {'python', 'rust', 'c', 'java'}

# pop() - Removes and returns a random element.
nums = {1, 2, 3, 4, 5, 6}
element = nums.pop()
print(element)  # 1

# ================================================================

# union() - Returns elements from both sets. (|)
set1 = {1, 2, 3}
set2 = {4, 5, 6}
# print(set1 | set2)
print(set1.union(set2))  # {1, 2, 3, 4, 5, 6}

# ================================================================

# intersection() - Returns common elements. (&)
set1 = {1, 2, 3}
set2 = {2, 3, 4}
# print(set1 & set2)
print(set1.intersection(set2))  # {2, 3}

# ================================================================

# difference() - Elements present in first set but not in second. (-)
set1 = {1, 2, 3, 4, 5, 6}
set2 = {3, 4, 8, 10}
# print(set1 - set2)
print(set1.difference(set2))  # {1, 2, 5, 6}

# ================================================================

# symmetric_difference() - Elements not common in both. (^)
set1 = {1, 2, 3}
set2 = {3, 4, 5}
# print(set1 ^ set2)
print(set1.symmetric_difference(set2))  # {1, 2, 4, 5}

# ================================================================
