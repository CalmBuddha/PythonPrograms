# ==================================================================
# List
# - Ordered collection of items.
# - List can contain heterogenous values.
# - Mutable (can change after creation).
# - List Methods: https://drive.google.com/file/d/1etnELHnZi8FVfUfveT3yRaOZEUaYZ_NI/view?usp=sharing
# ==================================================================

# How to create list
# - Use list()
# - Use []

bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles)

string = "Beautiful"
chars = list(string)
print(chars)    # ['B', 'e', 'a', 'u', 'f', 'i', 'f', 'u', 'l']
print([*string])  # ['B', 'e', 'a', 'u', 'f', 'i', 'f', 'u', 'l']

numbers = list(range(20))
print(numbers)
# [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]

# Lists are heterogenous
mixed = [10, "Dilip", 3.14, True, [1, 2, 3], {"age": 20}, (5, 6)]
print(mixed)

# Matrix
one_dimensional = [1, 2, 3, 4]
print(one_dimensional)

two_dimensional = [[1, 2],
                   [3, 4]]
print(two_dimensional)

three_dimensional = [[[1, 2],
                      [3, 4]],

                     [[5, 6],
                      [7, 8]]
                     ]
print(three_dimensional)

zeros = [0] * 20
print(zeros)  # [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

l1 = ['a', 'b', 'c']
l2 = [1, 2, 3]
print(l1 + l2)  # ['a', 'b', 'c', 1, 2, 3]

l1.extend(l2)
print(l1)  # ['a', 'b', 'c', 1, 2, 3]

# ==================================================================

# Indexing in list:
# my_list = [0, 1, 2, 3, 4]
# my_list = [-5, -4, -3, -2, -1]

# Accessing elements in the list.
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
print(bicycles[0])      # trek
print(bicycles[-1])     # specialized
print(bicycles[-2])     # redline

# ==================================================================

# Modifying elements in the list.
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)

motorcycles[0] = 'ducati'
print(motorcycles)  # ['ducati', 'yamaha', 'suzuki']

# ==================================================================

# Adding elements to a list using append().
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)  # ['honda', 'yamaha', 'suzuki']

motorcycles.append('ducati')
print(motorcycles)  # ['honda', 'yamaha', 'suzuki', 'ducati']

# ==================================================================

# Adding elements to a list using insert().
motorcycles = ['honda', 'yamaha', 'suzuki']
print(motorcycles)  # ['honda', 'yamaha', 'suzuki']

motorcycles.insert(0, 'ducati')
print(motorcycles)  # ['ducati', 'honda', 'yamaha', 'suzuki']

# ==================================================================

address = ['indus', 'institute']
address_extra = ['ahmedabad', 'gujarat']
address.extend(address_extra)
print(address)

# ==================================================================

# del keyword: 
# https://drive.google.com/file/d/1hnx1id5dBP6dbqbcb43_wh6easf7sugd/view?usp=sharing

# Removing element from list using del keyword.
motorcycles = ['honda', 'yamaha', 'suzuki']
del motorcycles[0]
print(motorcycles)  # ['yamaha', 'suzuki']

numbers = list(range(10))  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
del numbers[0:5]
print(numbers)  # [5, 6, 7, 8, 9]

# ==================================================================

# Removing elements from a list using pop().

# The pop() method removes the item
# from a list and it lets you work with
# that item after removing it.

motorcycles = ['honda', 'yamaha', 'suzuki']
popped_motorcycles = motorcycles.pop()
print(popped_motorcycles)  # suzuki
print(motorcycles)         # ['honda', 'yamaha']

motorcycles = ['honda', 'yamaha', 'suzuki']
popped_motorcycles = motorcycles.pop(1)
print(popped_motorcycles)  # yamaha
print(motorcycles)         # ['honda', 'suzuki']

# ==================================================================

# The remove() method removes an item
# from a list by its value.

# The remove() method deletes only the first occurrence
# of the value you specify. If there’s a possibility
# the value appears more than once in the list,
# you’ll need to use a loop to make sure all occurrences
# of the value are removed.
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
motorcycles.remove('ducati')
print(motorcycles)  # ['honda', 'yamaha', 'suzuki']

motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
print(motorcycles)
too_expensive = 'ducati'
motorcycles.remove(too_expensive)  # ['honda', 'yamaha', 'suzuki']
print(motorcycles)
print(f"{too_expensive.title()} is too expensive for me.")

# ==================================================================

# Removing all instances of specific values from a list.
pets = ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']

while 'cat' in pets:
    pets.remove('cat')

print(pets)  # ['dog', 'dog', 'goldfish', 'rabbit']

# ==================================================================

# Remove all elements from list using clear().
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']
motorcycles.clear()
print(motorcycles)  # []

# ==================================================================

# index() returns the index of the first match
# of the specified value. If the value is not
# found, it raises a ValueError.

numbers = [10, 20, 30, 40, 30]

if 30 in numbers:
    print(numbers.index(30))  # 2

# ==================================================================

# Sorting a list using sort().

# The sort() method changes the order of
# the list permanently.
cars = ['bmw', 'audi', 'toyota', 'subaru', 'tesla']
cars.sort()
print(cars)  # ['audi', 'bmw', 'subaru', 'tesla', 'toyota']

subjects = [
    ("English", 80),
    ("Maths", 100),
    ("Science", 95),
]

subjects.sort(key=lambda x: x[1])
print(subjects)
# [('English', 80), 
#  ('Science', 95), 
#  ('Maths', 100)]

# ==================================================================

cars = ['bmw', 'audi', 'toyota', 'subaru', 'tesla']
cars.sort(reverse=True)  # sorts in reverse-alphabetical order
print(cars)  # ['toyota', 'tesla', 'subaru', 'bmw', 'audi']

# ==================================================================

# Sorting a list using sorted().

# sorted():
# https://drive.google.com/file/d/1tkboP5mGGmx90ZP-JFbH47h-BlOIi004/view?usp=sharing

# To maintain the original order of a list
# but present it in a sorted order, you can
# use the sorted() function.
cars = ['bmw', 'audi', 'toyota', 'subaru', 'tesla']
print('Original list: ', cars)

print('Sorted list: ', sorted(cars))
print('Original list again: ', cars)

cars = ['bmw', 'audi', 'toyota', 'subaru', 'tesla']
print(sorted(cars, reverse=True))
# ['toyota', 'tesla', 'subaru', 'bmw', 'audi']

# ==================================================================

# Printing the list in reverse order using reverse().

# The reverse() method changes the order of a list permanently.
cars = ['bmw', 'audi', 'toyota', 'subaru', 'tesla']
cars.reverse()
print(cars)  # ['tesla', 'subaru', 'toyota', 'audi', 'bmw']

# ==================================================================

# Finding the length of a list using len().
cars = ['bmw', 'audi', 'toyota', 'subaru', 'tesla']
print('Length of the list:', len(cars))

# ==================================================================

# Count occurence of specific item.
numbers = [10, 20, 30, 40, 30, 50, 30]
print(numbers.count(30))  # 3

# ==================================================================

# List packing and unpacking
numbers = [1, 2, 3, 4, 5]
print(numbers)   # [1, 2, 3, 4, 5]
print(*numbers)  # 1 2 3 4 5

numbers = [1, 2, 3, 4, 5]
first, second, third, fourth, fifth = numbers
print(f"{first} {second} {third} {fourth} {fifth}")  # 1 2 3 4 5

numbers = [1, 2, 3, 3, 3, 3, 3]
first, second, *others = numbers
print(first)   # 1
print(second)  # 2
print(others)  # [3, 3, 3, 3, 3]

numbers = [1, 2, 3, 4, 5]
first, *others, last = numbers
print(first)   # 1
print(others)  # [2, 3, 4]
print(last)    # 3

# ==================================================================

# Looping through an entire list.

# A for loop is effective for looping
# through a list, but you shouldn’t
# modify a list inside a for loop
# because Python will have trouble
# keeping track of the items in the list.

games = ['God of War', 'Witcher 3', 'Red Dead Redemption 2']
for game in games:
    print(f"{game} - 10/10")

# ==================================================================

# Enumerate():
# https://drive.google.com/file/d/1Wl6h8p8VvHptUoJAKmUUpdH2dnFhFa-1/view?usp=sharing

# The enumerate() function in Python is a very useful built-in function
# that helps when iterating through a sequence (like a list, tuple,
# or string) and you also need the index of each item.

# enumerate() returns a pair (index, value) for each element in an iterable.

# Syntax: enumerate(iterable, start=0)

char_list = ['a', 'b', 'c', 'd', 'e', 'f']
for char in enumerate(char_list):
    print(char)
    # (0, 'a')
    # (1, 'b')
    # (2, 'c')
    # (3, 'd')
    # (4, 'e')
    # (5, 'f')

char_list = ['a', 'b', 'c', 'd', 'e', 'f']
for char in enumerate(char_list):
    print(f"{char[0]} {char[1]}")
    # 0 a
    # 1 b
    # 2 c
    # 3 d
    # 4 e
    # 5 f

char_list = ['a', 'b', 'c', 'd', 'e', 'f']
for index, value in enumerate(char_list):
    print(f"{index} {value}")
    # 0 a
    # 1 b
    # 2 c
    # 3 d
    # 4 e
    # 5 f

# ==================================================================

# Conversion to list.
numbers = list(range(2, 11, 2))     # range(start, end, step_size)
print(numbers)

# ==================================================================

# Square of each integer.
squares = []
for value in range(1, 11):
    squares.append(value**2)    # ** represents exponents

print(squares)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# ==================================================================

# Simple statistics with a list of numbers.
digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(max(digits))
print(min(digits))
print(sum(digits))

numbers = list(range(1, 1_000_001))
print(min(numbers))
print(max(numbers))
print(sum(numbers))

# ==================================================================

# List comprehension

# Syntax: 
# new_list = [expression for item in iterable]

# A list comprehension lets you create a new
# list in a single line of code.

# It is used when you want to make a list by
# iterating through iterable (like another
# list, range, etc.) and adding modified
# or filtered values to a new list.

# Instead of using map() and filter(), you can use list
# comprehensions to achieve the same result.

subjects = [
    ("English", 80),
    ("Maths", 100),
    ("Science", 95),
]
marks = [subject[1] for subject in subjects]
print(marks)  # [80, 100, 95]

squares = [value**2 for value in range(1, 11)]
print(f"Squares of 1-10: {squares}")  
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

even_nums = [num for num in range(21) if num % 2 == 0]
print(even_nums)  
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

even_numbers = [i for i in range(1, 51) if i % 2 == 0]
print(f"Even numbers from 1-50: {even_numbers}")

# ==================================================================

# Indexing in list:
# my_list = [0, 1, 2, 3, 4]

# Reverse indexing:
# my_list = [-5, -4, -3, -2, -1]

# Slicing a list

# Syntax: 
# sequence[start : end : step]

players = ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[0:3])      # ['charles', 'martina', 'michael']
print(players[:3])       # ['charles', 'martina', 'michael']
print(players[2:])       # ['michael', 'florence', 'eli']
print(players[0:4:2])    # ['charles', 'michael']
print(players[-4])       # martina
print(players[-3:])      # ['michael', 'florence', 'eli']
print(players[-3:-1])    # ['michael', 'florence']
print(players[-3:1])     # []
print(players[:])        # ['charles', 'martina', 'michael', 'florence', 'eli']
print(players[::-1])     # ['eli', 'florence', 'michael', 'martina', 'charles']

# ==================================================================

# Looping through a slice.
print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())

# ==================================================================

# Copying a list.
my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]
cousin_foods = my_foods.copy()

# ==================================================================


