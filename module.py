# --------------------------------
# MODULE
# --------------------------------
# A module is a Python file that contains reusable code
# such as functions, classes, or variables
# The file usually has a .py extension

# Some built-in Python modules include
# math, os, random, and re
# --------------------------------


# Python modules
import sys
from pprint import pprint
from random import randint
from random import choice

# Custom modules
import sample_module
from sample_module import make_pizza
from sample_module import make_pizza as mp
from sample_module import make_pizza, deliver_pizza
import sample_module as sm
from sample_module import *
from my_package import sales


print('\n1. ----------------------')


# Importing an entire module.
# Syntax: import module_name

sample_module.make_pizza(16, 'pepperoni')
sample_module.make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')


print('\n2. ----------------------')


# Importing specific functions.
# Syntax: from module_name import function_0, function_1, function_2

make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')


print('\n3. ----------------------')


# The as keyword is used to give an alias to a module, class, or function
# Syntax: from module_name import function_name as fn

# It is useful when a function name is too long
# or when it conflicts with an existing function name
# in the program

mp(16, 'pepperoni')
mp(12, 'mushrooms', 'green peppers', 'extra cheese')


print('\n4. ----------------------')


sm.make_pizza(16, 'pepperoni')
sm.make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')


print('\n5. ----------------------')


# Importing all functions from a module
# Syntax: from module_name import *

# This approach is generally discouraged
# It can cause name conflicts if the module
# defines functions with the same names as
# those already used in your project
# Such conflicts can lead to unexpected behavior


make_pizza(16, 'pepperoni')
make_pizza(12, 'mushrooms', 'green peppers', 'extra cheese')


print('\n6. ----------------------')


random_num = randint(1, 1000)
print(f"Random number between 1 and 1000: {random_num}")

players = ['charles', 'martina', 'michael', 'florence', 'eli']
lottery_winner = choice(players)
print(f"Lottery winner is {lottery_winner.title()}.")


print('\n7. ----------------------')


def get_winning_ticket(possibilities):
    """Return a winning ticket from a set of possibilities."""
    winning_ticket = []

    # We don't want to repeat winning numbers or letters, so we'll use a
    # while loop.
    while len(winning_ticket) < 4:
        pulled_item = choice(possibilities)

        # Only add the pulled item to the winning ticket if it hasn't
        # already been pulled.
        if pulled_item not in winning_ticket:
            winning_ticket.append(pulled_item)

    return winning_ticket


def check_ticket(played_ticket, winning_ticket):
    # Check all elements in the played ticket. If any are not in the
    # winning ticket, return False.
    for element in played_ticket:
        if element not in winning_ticket:
            return False

    # We must have a winning ticket!
    return True


def make_random_ticket(possibilities):
    """Return a random ticket from a set of possibilities."""
    ticket = []
    # We don't want to repeat numbers or letters, so we'll use a while loop.
    while len(ticket) < 4:
        pulled_item = choice(possibilities)

        # Only add the pulled item to the ticket if it hasn't already
        # been pulled.
        if pulled_item not in ticket:
            ticket.append(pulled_item)

    return ticket


possibilities = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'a', 'b', 'c', 'd', 'e']
winning_ticket = get_winning_ticket(possibilities)

plays = 0
won = False

# Let's set a max number of tries, in case this takes forever!
max_tries = 1_000_000

while not won:
    new_ticket = make_random_ticket(possibilities)
    won = check_ticket(new_ticket, winning_ticket)
    plays += 1
    if plays >= max_tries:
        break

if won:
    print("We have a winning ticket!")
    print(f"Your ticket: {new_ticket}")
    print(f"Winning ticket: {winning_ticket}")
    print(f"It only took {plays} tries to win!")
else:
    print(f"Tried {plays} times, without pulling a winner. :(")
    print(f"Your ticket: {new_ticket}")
    print(f"Winning ticket: {winning_ticket}")


print('\n8. ----------------------')


# --------------------------
# SYS.PATH
# --------------------------
# sys.path is a list of directory paths that Python
# uses to search for modules when you use the
# import statement.
#
# Refer: https://drive.google.com/file/d/1niDd2fq12_WScaZT3I0yd04mhqRDP83w/view?usp=sharing
# --------------------------


# import sys
pprint(sys.path, width=1)


print('\n9. ----------------------')


# --------------------------
# PACKAGES
# --------------------------
# Create an __init__.py file inside a folder
# to make that folder a Python package
#
# Syntax: from package_name.module_name import function_name
# Syntax: from package_name import module_name
# --------------------------


# from my_package import sales
sales.calc_sales()


print('\n10. ----------------------')


# Useful functions for module
# from my_package import sales
pprint(dir(sales), width=1)
print(sales.__name__)        # my_package.sales
print(sales.__package__)     # my_package
print(sales.__file__)


print('\n11. ----------------------')


# When module.py is run directly, its __name__ is set to "__main__"
# When the module is imported into another script,
# its __name__ becomes the module path
if __name__ == "__main__":
    print("module initialized")
