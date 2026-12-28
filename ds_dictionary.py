# ================================================================
#
# Dictionary
#
# - Video tutorial: https://youtu.be/RcZsTI5h0kg?si=CULySuAW3ay-sfdQ
#
# - Store data as key:value pair.
#
# - A Hash Map is a data structure that stores data as key-value pairs
#   and allows very fast insertion, lookup, and deletion. In Python,
#   the built-in dictionary (dict) is a hash map implementation.
#
# - Keys must be of an immutable type.
#   Keys can be int, str, float, bool, tuple*, frozenset.
#
# - Values can be any Python object.
#
# - Dictionary is unordered collection.
#
# - Dictionary is mutable.
#
# - Dictionary Methods:
#   https://drive.google.com/file/d/12SRY0uo5W2G3gNQy_IFz43HjlfM5NW2U/view?usp=sharing
#
# ================================================================

import numpy as np
from collections import defaultdict

# How to create dictionary:
# - Use dict()
# - Use {} 

# Empty dictionary is created
d = {}
print(d)  # {}

d = dict()
print(d)  # {}

alien = {
    'color': 'green',
    'points': 5
}
print(alien)  # {'color': 'green', 'points': 5}

alien = dict(color='green', points=5)
print(alien)  # {'color': 'green', 'points': 5}

# ================================================================

# Accessing values in dictionary.
alien = {
    'color': 'green',
    'points': 5,
    'action': ['attack', 'evade', 'hide']
}
print(alien['color'])   # green
print(alien['points'])  # 5
print(alien['action'])  # ['attack', 'evade', 'hide']

# To avoid an error when accessing a key
# that may not exist in the dictionary.
if 'color' in alien:
    print(alien['color'])  # green

# ================================================================

# Accessing values in a dictionary using get().

# The get() method lets you safely access a value from a dictionary.
# You can also provide a default value that will be returned if the
# key is not found.

# If you call get() without providing a default and the key does not exist,
# Python returns None. None is a special value that means “no value exists.”
# This is not an error—it simply indicates that the key was missing.

alien = {
    'color': 'green',
    'speed': 'slow'
}
point_value = alien.get('points', 'No point value assigned.')
print(point_value) 

# ================================================================

# Adding new key-value pairs in dictionary.
alien = {
    'color': 'green',
    'points': 5
}

alien['x_position'] = 0
alien['y_position'] = 25
print(alien)
# {'color': 'green', 'points': 5, 'x_position': 0, 'y_position': 25}

# ================================================================

two_table = {}
for x in range(1, 11):
    two_table[x] = x * 2

print(two_table)
# {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18, 10: 20}

# ================================================================

# Dictionary comprehension
two_table = {x: x*2 for x in range(1, 11)}
print(two_table)
# {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18, 10: 20}

data = [
    ("Alice", 85),
    ("Bob", 72),
    ("Charlie", 90),
    ("David", 68),
    ("Emma", 95)
]
data_dict = {x[0]: x[1] for x in data}
print(data_dict)
# {'Alice': 85, 'Bob': 72, 'Charlie': 90, 'David': 68, 'Emma': 95}

# ================================================================

summary = {
    'accuracy': 0.95,
    'precision': 0.85,
    'columns': np.array(['BMI', 'Age', 'Gender'])
}

# Get only scaler values
d = {key:value for key, value in summary.items()
        if not isinstance(value, np.ndarray)}

for k, v in d.items():
    print(f'{k}: {v}')
# accuracy: 0.95
# precision: 0.85

# ================================================================

# Unpacking operator for dictionary (**)
dic1 = {
    'a': 10,
    'b': 20
}
dic2 = {
    'c': 30,
    'd': 40
}

new_dic = {**dic1, **dic2, 'e': 50}
print(new_dic)  # {'a': 10, 'b': 20, 'c': 30, 'd': 40, 'e': 50}

# ================================================================

# Modifying values in dictionary.
alien = {
    'color': 'green'
}
print(f'The alien is {alien['color']}.')

alien['color'] = 'yellow'
print(f'The alien is now {alien['color']}.')

# ================================================================

alien_0 = {
    'x_position': 0,
    'y_position': 25,
    'speed': 'medium'
}
print(f"Original position: {alien_0['x_position']}")

# Move the alien to the right.
# Determine how far to move the alien based on its current speed.
if alien_0['speed'] == 'slow':
    x_increment = 1
elif alien_0['speed'] == 'medium':
    x_increment = 2
else:
    x_increment = 3  # This must be a fast alien.

# The new position is the old position plus the increment.
alien_0['x_position'] = alien_0['x_position'] + x_increment

print(f"New x-position: {alien_0['x_position']}")

# ================================================================

# Removing element from dictionary using del keyword.
alien = {
    'color': 'green',
    'points': 5
}
del alien['points']
print(alien)  # {'color': 'green'}

# ================================================================

# Looping through all the key-value pairs in a dictionary.
favorite_languages = {
    'suresh': 'python',
    'vinod': 'c',
    'raju': 'rust',
    'rohan': 'python',
}

for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}.")

# ================================================================

# Looping through all the keys in a dictionary.
favorite_languages = {
    'suresh': 'python',
    'vinod': 'c',
    'raju': 'rust',
    'rohan': 'python',
}

""" 
for name in favorite_languages:
    print(name.title()) 
"""

for name in favorite_languages.keys():
    print(name.title())

# ================================================================

favorite_languages = {
    'suresh': 'python',
    'vinod': 'c',
    'raju': 'rust',
    'rohan': 'python',
}
friends = ['vinod', 'raju']

for name in favorite_languages.keys():
    print(f"Hi, {name.title()}.")

    if name in friends:
        language = favorite_languages[name]
        print(f"\t{name.title()}, I see you love {language.title()}!")

# ================================================================

# Looping through a dictionary's key in a particular order.
favorite_languages = {
    'suresh': 'python',
    'vinod': 'c',
    'raju': 'rust',
    'rohan': 'python',
}

for name in sorted(favorite_languages.keys()):
    print(f"{name.title()}, thank you for taking the poll.")

# ================================================================

# Looping through all the unique values in a dictionary.
favorite_languages = {
    'suresh': 'python',
    'vinod': 'c',
    'raju': 'rust',
    'rohan': 'python',
}

print('The following languages have been mentioned:')
for language in set(favorite_languages.values()):
    print(language.title())

# ================================================================

favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
}

for name, language in favorite_languages.items():
    print(f"{name.title()}'s favorite language is {language.title()}.")

print("\n")

coders = ['phil', 'josh', 'david', 'becca', 'sarah', 'matt', 'danielle']
for coder in coders:
    if coder in favorite_languages.keys():
        print(f"Thank you for taking the poll, {coder.title()}!")
    else:
        print(f"{coder.title()}, what's your favorite programming language?")

# ================================================================

# Nesting
# You should not nest lists and dictionaries too deeply.

alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'yellow', 'points': 10}
alien_2 = {'color': 'red', 'points': 15}

# A list of dictionaries.
aliens = [alien_0, alien_1, alien_2]

for alien in aliens:
    print(alien)

# ================================================================

aliens = []

for alien_number in range(30):
    new_alien = {'color': 'green', 'points': 5, 'speed': 'slow'}
    aliens.append(new_alien)

for alien in aliens[0:3]:
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = 10
    elif alien['color'] == 'yellow':
        alien['color'] = 'red'
        alien['speed'] = 'fast'
        alien['points'] = 15

for alien in aliens[:5]:
    print(alien)

print("...")
print(f"Total number of aliens: {len(aliens)}")

# ================================================================

pets = []

# First pet
pet = {
    'animal type': 'python',
    'name': 'john',
    'owner': 'guido',
    'weight': 43,
    'eats': 'bugs',
}
pets.append(pet)

# Second pet
pet = {
    'animal type': 'chicken',
    'name': 'clarence',
    'owner': 'tiffany',
    'weight': 2,
    'eats': 'seeds',
}
pets.append(pet)

# Third pet
pet = {
    'animal type': 'dog',
    'name': 'peso',
    'owner': 'eric',
    'weight': 37,
    'eats': 'shoes',
}
pets.append(pet)

for pet in pets:
    print(f"\nHere's what I know about {pet['name'].title()}:")
    for key, value in pet.items():
        print(f"\t{key}: {value}")

# ================================================================

# List value in a dictionary.
pizza = {
    'crust': 'thick',
    'toppings': ['mushrooms', 'extra cheese'],
}

print(f"You ordered a {pizza['crust']}-crust pizza "
      "with the following toppings:")

for topping in pizza['toppings']:   # pizza['toppings'] returns a list
    print(f"\t{topping}")

# ================================================================

favorite_languages = {
    'jen': ['python', 'rust'],
    'sarah': ['c'],
    'edward': ['rust', 'go'],
    'phil': ['python', 'haskell'],
}

for name, languages in favorite_languages.items():
    print(f"\n{name.title()}'s favorite languages are:")
    for language in languages:
        print(f"\t{language.title()}")

# ================================================================

# A dictionary in a dictionary.
users = {
    'aeinstein': {
        'first': 'albert',
        'last': 'einstein',
        'location': 'princeton',
    },

    'mcurie': {
        'first': 'marie',
        'last': 'curie',
        'location': 'paris',
    },
}

# Looping through the outer dictionary
for username, user_info in users.items():
    print(f"Username: {username}")

    # Extract and format the nested information
    full_name = f"{user_info['first']} {user_info['last']}"
    location = user_info['location']

    print(f"\tFull name: {full_name.title()}")
    print(f"\tLocation: {location.title()}")

# ================================================================

# Default dictionary in python.
# Refer: https://drive.google.com/file/d/1Tmufl8n_j048whJSvQfixOzmE56SU1h4/view?usp=sharing

# from collections import defaultdict

# Find duplicate values.
nums = [5, 2, 8, 2, 1, 5, 9, 3, 8, 7, 1]
d = defaultdict(int)

for i in range(len(nums)):
    d[nums[i]] += 1

dv = []  # list of duplicate values
for i, j in d.items():
    if j > 1:
        dv.append(i)

print(dv)  # [5, 2, 8, 1]


# ================================================================

# Dictionary equality

alien1 = {
    'color': 'green',
    'points': 5,
    'action': ['attack', 'evade', 'hide']
}

alien2 = {
    'color': 'green',
    'points': 5,
    'action': ['attack', 'evade', 'hide']
}

print(alien1 == alien2)  # True


