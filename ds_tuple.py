# ================================================================
# Tuple
#
# - Ordered collection of items
# - Tuple can contain heterogenous values.
# - Immutable (cannot modify after creation)
# - Tuple Methods: https://drive.google.com/file/d/1HtW_5unAj3fFZzyq2tRYuFZdXRuLWuwp/view?usp=sharing
# ================================================================

from collections import namedtuple

# How to create tuple
# - Use tuple()
# - Use ()

t = ()
print(t)  # ()

t = tuple()
print(t)  # ()

t = ('apple', 'banana', 'cherry')
print(t)  # ('apple', 'banana', 'cherry')

# Tuple without parentheses.
t = 'apple', 'banana', 'cherry'
print(t)  # ('apple', 'banana', 'cherry')

my_t = 3,
print(type(my_t))  # <class 'tuple'>

my_t = 1, 2, 3
print(type(my_t))  # <class 'tuple'>

my_t = (3, )
print(type(my_t))  # <class 'tuple'>

t = (1, 2) + (3, 4)
print(t)  # (1, 2, 3, 4)

t = (10, 20) * 5
print(t)  # (10, 20, 10, 20, 10, 20, 10, 20, 10, 20)

# Creating tuple from iterable.
t = tuple([1, 2, 3])
print(t)  # (1, 2, 3)

t = tuple("Python")
print(t)  # ('P', 'y', 't', 'h', 'o', 'n')

# ================================================================

# Accessing elements in the tuple.
dimensions = (100, 50)
print(dimensions[0])  # 100
print(dimensions[1])  # 50

# Slicing
point = (1, 2, 3)
print(point[0:2])  # (1, 2)

# ================================================================

# Tuple unpacking
point = (1, 2, 3)

x, y, z = point
print(x, y, z)  # 1 2 3
print(*point)   # 1 2 3

# ================================================================

# Looping through all values in a tuple.
dimensions = (100, 50, 20, 10)
for dimension in dimensions:
    print(dimension)

# ================================================================

# Tuples have only two built-in methods: count & index.
dimensions = (100, 50, 20, 100, 80, 30, 100)
print(dimensions.count(100))  # 3

colors = ("red", "green", "blue", "yellow", "black", "blue")
get_index = colors.index("blue")
print(f"Blue color is at index {get_index}.")  # 2

# ================================================================

# all() returns True if all element are True or if tuple is empty.
nums = (4, 5, 1)
print(all(nums))  # True

nums = ()
print(all(nums))  # True

# ================================================================

# any() return True if any element of the tuple is True.
# If tuple is empty, return False.

t = (False, False, True, False, False)
print(any(t))  # True

t = ()
print(any(t))  # False

# ================================================================

# Named Tuple

# A Named Tuple is an advanced form of a tuple
# provided by the collections module.

# It allows you to access tuple elements using
# names (fields) instead of only index numbers.

# Refer: https://drive.google.com/file/d/1dQKZp03Hh8HryMsdd49NeCDjiJi_wCdD/view?usp=sharing

# from collections import namedtuple

Point = namedtuple("Point", ['x', 'y'])
p1 = Point(x=1, y=2)
p2 = Point(1, 2)

print(p1.x)        # 1
print(p1.y)        # 2
print(p1[0])       # 1
print(p1[1])       # 2

print(p2.x)        # 1
print(p2.y)        # 2
print(p2[0])       # 1
print(p2[1])       # 2

print(p1 == p2)    # True

# ================================================================
