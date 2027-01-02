# ==================================================
# PYTHON BEGINNER TUTORIAL
# ==================================================

# Naming Conventions
# - Python is case-sensitive
# - Variable and function names typically use snake_case

# Python is dynamically typed means variable data type
# don't need to be declared.

# Learning Resources
# - Full Course:
#   https://youtube.com/playlist?list=PLDV_82RVie5s&si=UXZADMSD6rb2P1Y8
#
# - Primitive Types Guide:
#   https://drive.google.com/file/d/1bUTm8mwYVHTOVzIo2LFtJcGWwgmNJN6F/view?usp=sharing

# ==================================================

# Prevent showing --more-- in terminal for python documentation
# $env:MANPAGER = "type"

# Python code:
# import pydoc
# pydoc.pager = print

# Documentation in external editor.
# python -m pydoc random > help.txt

# ==================================================


import math


print('\n1. ----------------------')


# Print function.

# When you need to break up a long line in a print() call,
# choose an appropriate point at which to break the line
# being printed, and end the line with a quotation mark.
# Indent the next line, add an opening quotation mark,
# and continue the string.
print('"Education should not be about learning facts and figures, '
      'education should train the mind to think."'
      '\n- Albert Einstein')


print('\n1.1')

print('Hello World')
print("Hello World")
print('''
Hello 
Python
World
''')

print('\n1.1.1')

# ==================================================
# Help in python.
# ==================================================

# / and * in python documentation:
# https://drive.google.com/file/d/1ZPUxPtyxVb_exkk_8O63URrcvfgOOYrM/view?usp=sharing

help(print)

# Shows all available methods of an object.
from pprint import pprint
pprint(dir(math))

print('\n1.2')

print("*" * 5)

print('\n1.3')

f_name = "Morgan"
l_name = "Black"

# { } - Expression placeholder
print("My first name is {} and my last name is {}".format(f_name, l_name))
print("My first name is {0} and my last name is {1}".format(f_name, l_name))
print("My last name is {1} and my first name is {0}".format(f_name, l_name))
print("My first name is {f} and my last name is {l}".format(f=f_name, l=l_name))

# Print without adding newline.
print("I am morgan black", end="")

print('\n2.')


# Variables (Identifiers)

# Use descriptive variable names to
# improve readability and understanding.

# It’s much better to think of variables as labels
# that you can assign to values. You can also say
# that a variable references a certain value.

student_count = 1000
rating = 4.5
is_representative = False
course_name = "Python Programming"

message = "Hello!"
print(message)
message = "Hello! Parvat"
print(message)

# Simultaneous assignment
a, b = 10, 20   # 10, 20 is a tuple that gets unpacked
print(a, b)     # 10 20

x, y, z = 0, 0, 0
print(x, y, z)  # 0 0 0

# CONSTANTS
# Python doesn’t have built-in constant types,
# but Python programmers use all capital letters
# to indicate a variable should be treated as a
# constant and never be changed.
MAX_CONNECTIONS = 5000

# Swapping variable
a, b = 10, 20
a, b = b, a   # b, a is a tuple that gets unpacked
print(a, b)   # 20 10

print('\n3. ----------------------')

# String
# String is immutable.

# Single, double or triple quotes can be used around the strings.
message1 = 'I told my friend, "Python is my favorite language!"'
message2 = "The language 'Python' is named after Monty Python, not the snake."
message3 = """
Hello
Python
World!
"""
print(message3)

# Changing case in a string
name = "ada lovelace"
print(name.title())  # Ada lovelace

name = "Ada Lovelace"
print(name.upper())  # ADA LOVELACE

name = "ADA LOVELACE"
print(name.lower())  # ada lovelace

# Show length of the string
print("Length of String -> ", len(name))  # 12

# Slicing
# Syntax: sequence[start : end : step]
# Visualize start, end, step in terms of index.
name = "Dilip Ale"
print(name[0])          # D
print(name[-1])         # e
print(name[0:5])        # Dilip
print(name[0:])         # Dilip Ale
print(name[:])          # Dilip Ale
print(name[:5])         # Dilip
print(name[0:7:2])      # DlpA
print(name[2:-1])       # lip Al
print(name[::-1])       # elA piliD
print(name[2:2])        # ""
         

age = "\"Nineteen\""    # escape character "\"
print(age)              # "Nineteen"

# Reverse the string.
full_name = 'Neil Armstrong'
print(f"Original string: {full_name}")  # Arthur Morgan
reverse_full_name = full_name[::-1]
print(f"Reversed string: {reverse_full_name}")  # nagroM ruhtrA

# count() - It is a string method used to count the
# number of occurrences of a specified substring
# within a given string.
thing = "Bottle"
total_count = thing.count('t')
print(f"Total number of 't' in the {thing} : {total_count}")  # 2

# islower() - It is a string method used to
# check if all cased characters in a string
# are lowercase.
profession = "engineer"
print(profession.islower())  # True

# isupper() - It is a string method that checks
# if all cased characters in a string are uppercase.
size = "XXL"
print(size.isupper())   # True

# #istitle() - It is a string method used to
# check if a string follows the rules of
# "title case".
book = "Brave New World"
print(book.istitle())   # True

# f-strings (f stands for formatted)
# {} - variable interpolation
first_name = "dilip"
last_name = "ale"
full_name = f"{first_name} {last_name}"
message = f"Hello! {full_name.title()}"  # Hello! Dilip Ale
print(message)

animal = "peacock"
print(animal.upper())  # PEACOCK
print(animal.lower())  # peacock
print(animal.title())  # Peacock

# Whitespace (space, tabs, and end-of-line symbols)
print("\tMonty Python")
print("Languages:\nC++\nJava\nPython")

# Stripping whitespace
animal_space = "   Peacock   "
print(animal_space.strip())         # remove whitespace
print(animal_space.lstrip())        # remove whitespace from left side
print(animal_space.rstrip())        # remove whitespace from right side

# Remove prefixes
url = 'https://google.com'
print(url.removeprefix('https://'))  # google.com

# Remove suffixes
file_name = 'settings.txt'
print(file_name.removesuffix('.txt'))  # settings

bird = "sparrow"
print(bird.find("row"))             # 4
print("spa" in bird)                # True
print("crow" not in bird)           # True
print(bird.replace("r", "m"))       # spammow

# The join() method combines multiple strings from an iterable
# into a single string using a specified separator.
names = ["Rohan", "Manan", "Kamlesh"]
print("List of names:", ", ".join(names))

# Centers the string within a specified width using center().
print("Python".center(10, "*"))  # **Python**


print('\n4. ----------------------')


# Numbers

# Underscores can be used in number for better readability
universe_age = 14_000_000_000
print(universe_age)  # 14000000000

# Complex number
x = 1 + 2j

# Arithmetic operators
print(10 + 3)       # 13
print(0.2 + 0.1)    # 0.30000000000000004
print(10 - 3)       # 7
print(10 * 3)       # 30
print(10 % 3)       # 1
print(10 / 3)       # 3.3333333333333335
print(10 // 3)      # 3 (floor division)
print(10 ** 3)      # 1000 (exponentiation)
print(2 + 3 * 4)    # 14
print((2 + 3) * 4)  # 20

x = 10
x += 5
print(x)  # 15

print()

print(round(2.7))       # 3
print(abs(-6.7))        # 6.7
print(math.ceil(4.2))   # 5
print(math.floor(4.2))  # 4

print()

# Comparison operators
print(10 > 3)         # True
print(10 >= 3)        # True
print(10 < 20)        # True
print(10 <= 20)       # True
print(10 == 3)        # False
print(10 == "10")     # False
print(10 != "10")     # True

print("bag" > "apple")    # True
print("bag" == "BAG")     # False

# Chaining comparison operators
age = 22
if 18 <= age < 60:
    print("Eligible age")

# Single line if statement
age = 22
if age > 18: print("Vote")

# Compact if-else statement
if 5 > 10: print("yes")
else: print("no")

# Ternary operator
# Syntax: value_if_true if condition else value_if_false
age = 12
message = "Allowed" if age >= 18 else "Not allowed" 
print(message)

# Logical operator (and, or, not)
# Logical operator perform short-circuit evaluation.
high_income = True
good_credit = True
student = False

if (high_income or good_credit) and not student:
    print("Eligible for loan")
else:
    print("Not eligible for loan")


print('\n5. ----------------------')

"""
# Type conversion
x = input("x: ")    # user input is taken as string
print(type(x))      
y = int(x) + 1      
print(f"x: {x}, y: {y}")
"""

x = "10"
print(type(x))   # <class 'str'>

cx = int(x)
print(type(cx))  # <class 'int'>

print('\n5.1 ----------------------')

# Use type() function to show object's type.
count = 100           # Integer
price = 15.5          # Float
isEligible = True     # Boolean
firstName = "Dilip"   # String
print(type(count))
print(type(price))
print(type(isEligible))
print(type(firstName))

print('\n5.2 ----------------------')

# Boolean conversion results
print(bool(0))          # False
print(bool(1))          # True
print(bool(-1))         # True
print(bool(5))          # True
print(bool(""))         # False
print(bool("False"))    # True


print('\n6. ----------------------')


# Conditional statements
temperature = 40
if temperature > 32:
    print("It's warm outside.")
elif temperature > 20:
    print("It's nice outside.")
else:
    print("It's cold outside.")


print('\n7. ----------------------')


# For loop
# range(start, end, step_size)
# end index is excluded
for number in range(1, 10, 2):
    print("Attempt ", number, number * ".")

print("")

# For only iteration
for _ in range(10):
    print("Don't need index")

# For-else loop
condition = False
for number in range(4):
    print("Attempt")
    if condition:
        print("Successful")
        break
else:
    print("Attempted 4 times and failed")

print()

# Nested loop
print("Coordinates:")
for x in range(4):
    for y in range(3):
        print(f"({x}, {y})")

print("")

# While loop
number = 100
while number > 0:
    print(number)
    number //= 2

"""
command = ""
print("Type \"quit\" to exit")
while command.lower() != "quit":
    command = input(">")
    print("ECHO", command)
"""

print('\n8. ----------------------')


# Iterables
# range() returns object which is iterable.
for x in range(5):
    print(x)

# String object is iterable.
for x in "Python":
    print(x)


print('\n9. ----------------------')


# Funtions
# By default function returns "none" value.


def call_function():
    print("Function is called.")


call_function()


# Different parameters in function: https://drive.google.com/file/d/16lShxId-_iqRrt-k6AFdvt-1rMF7u4z3/view?usp=sharing
# Positional arguments is used.
def greet(first_name, last_name):
    print(f"Hello {first_name} {last_name}")


greet("Albert", "Einstein")
greet("Stephan", "Hawking")


def add_number(para1, para2):
    return para1 + para2


print(add_number(10, 20))


# Keyword arguments is used.
def increment(number, by):
    return number + by


print(increment(2, by=1))


# Default arguments is used.
def decrement(number, by=1):
    return number - by


print(decrement(10))


# Variable-length arguments.
# *args
# **kwargs
def multiply(*numbers):
    result = 1
    for n in numbers:
        result *= n
    return result


print(multiply(1, 2, 3, 4, 5))


print('\n10. ----------------------')


# Membership operators - Checks whether a value
# exists in a sequence (list, tuple, set or dict).
x = [1, 2, 3]
print(1 in x)       # True
print(1 not in x)   # False


print('\n11. ----------------------')


# Identity operators - Checks whether two variables
# refer to the same object in memory.
x = [1, 2]
y = [3, 4]
z = x

print(z is x)       # True
print(z is not y)   # True
print(x is y)       # False

# Exact class match
print(type(False) is int)    # False
print(type(False) is bool)   # True


print('\n12. ----------------------')

# ==================================================
# Enumerate
# ==================================================

# Refer : https://drive.google.com/file/d/1Wl6h8p8VvHptUoJAKmUUpdH2dnFhFa-1/view?usp=sharing

# The enumerate() function in Python is a very useful built-in function
# that helps when iterating through a sequence (like a list, tuple,
# or string) and you also need the index of each item.

# enumerate() returns a pair (index, value) for each element in an iterable.

# Syntax: enumerate(iterable, start=0)

colors = ["red", "green", "blue", "yellow", "black"]

for index, value in enumerate(colors):
    print(index, value)


print('\n13. ----------------------')

# ==================================================
# Unpacking operator (*) (**)
# ==================================================

# Unpack iterable object.
mixed = [*range(5), *"Python"]
print(mixed)  # [0, 1, 2, 3, 4, 'P', 'y', 't', 'h', 'o', 'n']


print('\n13.1 ----------------------')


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


print('\n14. ----------------------')

# Copy 
nums = [10, 2, 1, 7, 8, 6, 3]
nums_copy = nums.copy()
print(nums_copy)


print('\n15. ----------------------')


# Sequence repetition
marks = [10] * 5
print(marks)

# ==================================================
# match-case (similar to switch)
# ==================================================

def get_status(code):
    match code:
        case 200:
            return "success"
        case 404:
            return "Not found"
        case 500:
            return "Unknown Status"
print(get_status(200))  # success
