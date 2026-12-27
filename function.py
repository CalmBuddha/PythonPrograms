# Function

# Functions are named blocked of code
# designed to do one specific job.

# Built-in Functions in Python:
# https://drive.google.com/file/d/13nur0zuXJgfrSog_Ssrbc9TpKOPNpMxu/view?usp=sharing
# https://drive.google.com/file/d/1b7ZWfsXwBGnWwAfjPOSPFSuhDlw02nJa/view?usp=sharing
#
# Different parameters in function: 
# https://drive.google.com/file/d/16lShxId-_iqRrt-k6AFdvt-1rMF7u4z3/view?usp=sharing

from functools import reduce


print('\n1. ----------------------')


# def means function definition.
def greet_user():
    """Display a simple greeting."""  # docstring
    print("Hello!")


greet_user()  # function call


# ==========================================================
# The type hint does not enforce the type at runtime. It is mainly for:
# - Readability
# - IDE autocomplete
# - Static type checkers
# ==========================================================

def twoSum(para1: int, para2: list[int]) -> list[int]:
    pass

# ==========================================================


print('\n2. ----------------------')


# Passing information to a function.

# People sometimes speak of arguments and
# parameters interchangeably. Don’t be
# surprised if you see the variables in
# a function definition referred to as
# arguments or the variables in a function
# call referred to as parameters.
def greet_user(username):    # username is a parameter
    """Display a simple greeting."""
    print(f"Hello, {username.title()}!")


greet_user('Jesse')    # Jesse is an argument

print('\n3. ----------------------')

# Positional arguments.

# Passed in correct order.

# When you call a function, Python must
# match each argument in the function
# call with a parameter in the function
# definition.


def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet('hamster', 'harry')
describe_pet('dog', 'willie')

print('\n4. ----------------------')

# Keyword arguments.

# Passed using variable name.

# A keyword argument is a name-value pair that
# you pass to a function. You directly associate
# the name and the value within the argument,
# so when you pass the argument to the function,
# there’s no confusion.

# When specifying keyword arguments, do not
# include spaces around the equal sign.


def describe_pet(animal_type, pet_name):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet(animal_type='hamster', pet_name='harry')

print('\n5. ----------------------')

# Default arguments.

# Have a predefined value.

# When writing a function, you can define
# a default value for each parameter. If
# an argument for a parameter is provided
# in the function call, Python uses the
# argument value. If not, it uses the
# parameter’s default value.

# When you use default values, any parameter with a
# default value needs to be listed after all the
# parameters that don’t have default values.
# This allows Python to continue interpreting
# positional arguments correctly.

# If you specify a default value for a
# parameter, no spaces should be used
# on either side of the equal sign.


def describe_pet(pet_name, animal_type='dog'):
    """Display information about a pet."""
    print(f"\nI have a {animal_type}.")
    print(f"My {animal_type}'s name is {pet_name.title()}.")


describe_pet('willie')
describe_pet(pet_name='harry', animal_type='hamster')


print('\n5.1 ----------------------')


# Returning a simple value
def get_formatted_name(first_name, last_name, middle_name=''):
    '''Return a full name, neatly formatted.'''
    full_name = f"{first_name} {middle_name} {last_name}"
    return full_name.title()


musician = get_formatted_name('arijit', 'singh')
print(musician)


print('\n6. ----------------------')


# Empty string '' evaluates to false.
def get_formatted_name(first_name, last_name, middle_name=''):
    """Return a full name, neatly formatted."""
    if middle_name:
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"
    return full_name.title()


musician = get_formatted_name('jimi', 'hendrix')
print(musician)
musician = get_formatted_name('john', 'hooker', 'lee')
print(musician)


print('\n7. ----------------------')


# Returning a dictionary.
# None evaluates to false.
def build_person(first_name, last_name, age=None):
    """Return a dictionary of information about a person."""
    person = {'first': first_name, 'last': last_name}
    if age:
        person['age'] = age
    return person


musician = build_person('arijit', 'singh', age=42)
print(musician)


print('\n8. ----------------------')


# Passing a list to function.
def greet_users(names):
    """Print a simple greeting to each user in the list."""
    for name in names:
        print(f"Hello! {name}.")


usernames = ['hannah', 'ty', 'margot']
greet_users(usernames)


print('\n8. ----------------------')


# Modifying a list in a function.

# When you pass a list to a function,
# the function can modify the list.
# Any changes made to the list inside
# the function’s body are permanent


def print_models(unprinted_designs, completed_models):
    """
    Simulate printing each design, until none are left.
    Move each design to completed_models after printing.
    """
    while unprinted_designs:
        current_design = unprinted_designs.pop()
        print(f"Printing model: {current_design}")
        completed_models.append(current_design)


def show_completed_models(completed_models):
    """Show all the models that were printed."""
    print("\nThe following models have been printed:")
    for completed_model in completed_models:
        print(completed_model)


unprinted_designs = ['phone case', 'robot pendant', 'dodecahedron']
completed_models = []

print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)

""" 
# Preventing function from modifying a list.
print_models(unprinted_designs[:], completed_models)
show_completed_models(completed_models)
print(unprinted_designs) 
"""


print('\n9. ----------------------')


# Passing an arbitrary numbers of arguments.

# Python packs the arbitrary arguments into a tuple.

# You’ll often see the generic parameter name *args,
# which collects arbitrary positional arguments.


def make_pizza(*toppings):
    """Print the list of toppings that have been requested."""
    print(toppings)


make_pizza('pepperoni')
make_pizza('mushrooms', 'green peppers', 'extra cheese')


print('\n10. ----------------------')


def make_pizza(*toppings):
    """Summarize the pizza we are about to make."""
    print("\nMaking a pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")


make_pizza('pepperoni')
make_pizza('mushrooms', 'green peppers', 'extra cheese')


print('\n11. ----------------------')


# Mixing positional and arbitrary arguments.
def make_pizza(size, *toppings):
    """Summarize the pizza we are about to make."""
    print(f"\nMaking a {size}-inch pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")


make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')


print('\n12. ----------------------')


# Arbitrary keyword arguments (**kwargs).

# You can write functions that accept as many
# key-value pairs as the calling statement
# provides.

# You’ll often see the parameter name **kwargs
# used to collect nonspecific keyword arguments.


def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info


user_profile = build_profile('albert', 'einstein',
                             location='princeton',
                             field='physics')
print(user_profile)


print('\n13. ----------------------')


def make_car(manufacturer, model, **options):
    """Make a dictionary representing a car."""
    car_dict = {
        'manufacturer': manufacturer.title(),
        'model': model.title(),
    }
    for option, value in options.items():
        car_dict[option] = value

    return car_dict


my_outback = make_car('subaru', 'outback', color='blue', tow_package=True)
print(my_outback)

my_old_accord = make_car('honda', 'accord', year=1991, color='white',
                         headlights='popup')
print(my_old_accord)


print('\n14. ----------------------')


# Lambda function

# Syntax: lambda parameters: expression

# A lambda function in Python is a small,
# anonymous function (a function without
# a name) that you can define in a
# single line using the keyword lambda.

# It is not a higher-order function.

# square = lambda n: n * n
# print(square(2))


print('\n15. ----------------------')


subjects = [
    ("English", 80),
    ("Maths", 100),
    ("Science", 95),
]

subjects.sort(key=lambda x: x[1])
print(subjects)
# [('English', 80), ('Science', 95), ('Maths', 100)]


print('\n16. ----------------------')


# Higher-Order functions: 
# https://drive.google.com/file/d/12MoU1Noe41dSuVUgmt9wxGqRY0vEmAxf/view?usp=sharing

# A Higher-Order function is a function that
# either takes another function as an
# argument or returns a function.


print('\n16.1 ----------------------')


# Map function

# Syntax -> map(function, iterable)

# Applies a function to all elements.

# The map() function applies a given function
# to each item in an iterable (like a list,
# tuple, etc.) and returns a map object
# (which is an iterator).

# It is a higher-order function.

nums = [2, 3, 4]
exponent_nums = list(map(lambda x: x**2, nums))
print(exponent_nums)
# [4, 9, 16]

print()

subjects = [
    ("English", 80),
    ("Maths", 100),
    ("Science", 95),
]
marks = list(map(lambda x: x[1], subjects))
print(marks)  # [80, 100, 95]


print('\n17. ----------------------')


# Filter function

# Syntax -> filter(function, iterable)

# Filters elements based on condition.

# The filter() function is used to filter elements
# from an iterable (like a list, tuple, etc.)
# based on whether they satisfy a condition.

# It is a higher-order function.

nums = [1, 2, 3, 4, 5, 6]  # [False, False, False, True, True, True]
updated_nums = list(filter(lambda x: x > 3, nums))
print(updated_nums)  # [4, 5, 6]

print()

nums = [1, 2, 3, 4, 5, 6]
even_nums = list(filter(lambda x: x % 2 == 0, nums))
print(even_nums)  # [2, 4, 6]


print('\n18. ----------------------')


# Reduce function

# from functools import reduce
# Syntax -> reduce(function, iterable)

# Reduces list to a single value.

# The reduce() function is used to apply a function
# cumulatively to the items of an iterable
# (like a list), reducing it to a single value.

# It is a higher-order function.

nums = [1, 2, 3, 4, 5]
result = reduce(lambda a, b: a + b, nums)
print(result)  # 15


print('\n19. ----------------------')

# Refer:
# https://drive.google.com/file/d/1v6yu7MPb5s7ZZKxDPA4kW4HDnIRAPcru/view?usp=sharing

# Zip Function

# Syntax -> zip(iterable1, iterable2, ..., iterableN)

# The zip() function in Python takes two or more
# iterables (like lists, tuples, strings, etc.)
# and combines them element-wise into tuples.

# It pairs elements from each iterable by
# their position.

# If the iterables are of different lengths,
# zip() stops at the shortest one.

list_one = [1, 2, 3]
list_two = [10, 20, 30]

x = list(zip(list_one, list_two))
print(x)
# [(1, 10), (2, 20), (3, 30)]

x = list(zip("abc", list_one, list_two))
print(x)
# [('a', 1, 10), ('b', 2, 20), ('c', 3, 30)]


print('\n20. ----------------------')


# Enumerate() : 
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
# Unpacking tuple into index & value.
for index, value in enumerate(char_list):
    print(f"{index} {value}")
    # 0 a
    # 1 b
    # 2 c
    # 3 d
    # 4 e
    # 5 f


print('\n20. ----------------------')


# In Python, functions are first-class objects, which means:
#   - You can assign them to a variable,
#   - Pass them as arguments,
#   - Or return them from another function.


def greet(name):
    return f"Hello, {name}!"


say_hello = greet
print(say_hello("Alice"))


print('\n20.1----------------------')


# Function passing as argument
def add(a, b):
    return a + b


def operate(func, x, y):
    return func(x, y)  # func is a function passed as argument


result = operate(add, 5, 3)
print(result)  # 8

print('\n21.----------------------')


# Python uses pass by object reference.
# Refer: https://drive.google.com/file/d/1nVJNAoo8f4zfz95Sksl6ueS8icBFf1Yc/view?usp=sharing

# Pass by value (Immutable objects)
def modify(x):
    x = x + 10
    print("Inside function:", x)


num = 5
modify(num)
print("Outside function:", num)


print("-----")


# Pass by reference (Mutable objects)
def modify(lst):
    lst.append(100)
    print("Inside function:", lst)


nums = [1, 2, 3]
modify(nums)
print("Outside function:", nums)


print('\n22.----------------------')


# Recursive function.
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


result = factorial(5)
print(result)


print('\n23.----------------------')


def my_decorator(func):
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper


@my_decorator
def say_hello():
    print("Hello!")


say_hello()


print('\n24.----------------------')


# Problem statement:
# If given number is divisible by 3 and 5, return "fizz_buzz".
# If given number is divisible only by 3, return "fizz".
# If given number is divisible only by 5, return "buzz".
# If given number is neither divisible by 3 nor 5, return "buzz".

""" 
def fizz_buzz(num):
    if (num % 3 == 0) or (num % 5 == 0):
        if (num % 3 == 0) and (num % 5 == 0):
            return "fizz_buzz"
        elif num % 3 == 0:
            return "fizz"
        else:
            return "buzz"
    else:
        return num


print(fizz_buzz(15))  # fizz_buzz 
"""

def fizz_buzz(num):
    if (num % 3 == 0) and (num % 5 == 0):
        return "fizz_buzz"
    if num % 3 == 0:
        return "fizz"
    if num % 5 == 0:
        return "buzz"
    return num

print(fizz_buzz(15))  # fizz_buzz


# ==========================================================

# A closure allows a function to access and remember variables
# from its enclosing scope even after the enclosing function
# has finished execution.

# nonlocal keyword can only be used inside nested function.

# Code explaination:
# https://drive.google.com/file/d/1bn_1dQMCzWCdnX_x2K7H5Nmu4w46euNm/view?usp=sharing

def outer():
    x = 10

    def inner():
        nonlocal x  # closure
        x += 5
        return x

    return inner  # return the function reference without executing it

a = outer()
b = outer()

print(a())  # 15
print(a())  # 20
print(b())  # 15
print(a())  # 25
print(b())  # 20

