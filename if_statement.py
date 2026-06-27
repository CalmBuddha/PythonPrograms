# if statement

"""
if conditional_test:
    do_something
"""

print('\n1.')

cars = ['audi', 'bmw', 'subaru', 'toyota']

for car in cars:
    if car == 'bmw':        # equality operator
        print(car.upper())
    else:
        print(car.title())

print('\n2.')

requested_topping = 'mushrooms'

if requested_topping != 'anchovies':    # inequality operator
    print("Hold the anchovies!")

print('\n3.')

# Numerical comparisons.
# ==
# !=
# <
# <=
# >
# >=
answer = 17

if answer != 42:
    print("That is not the correct answer. Please try again!")

print('\n4.')

# Check multiple conditions using and & or.
ramesh_age = 20
suresh_age = 19

if (ramesh_age > 18) and (suresh_age > 18):
    print("Enter.")
else:
    print("Entry denied.")

print('\n5.')

ramesh_age = 15
suresh_age = 25

if (ramesh_age > 18) or (suresh_age > 18):
    print("Enter.")
else:
    print("Entry denied.")

print('\n6.')

# Check whether a value is in the list (membership).
requested_toppings = ['mushrooms', 'onions', 'pineapple']

if 'mushrooms' in requested_toppings:
    print('Yes')
else:
    print('No')

if 'pepperoni' in requested_toppings:
    print('Yes')
else:
    print('No')

print('\n7.')

# Check whether a value is not in the list (membership).
banned_users = ['andrew', 'carolina', 'david']
user = 'marie'

if user not in banned_users:
    print(f"{user.title()}, you can post a response if you wish.")

print('\n8.')

# Boolean expressions
game_active = True

if game_active:
    print('Game is running.')
else:
    print('Game is not running.')

print('\n9.')

# if-elif-else chain
age = 12

if age > 0 and age < 4:
    price = 1
elif age < 18:
    price = 25
else:
    price = 40

print(f'Your admission cost is ${price}.')

print('\n10.')

# Using if statements with lists
requested_toppings = ['mushrooms', 'green peppers', 'extra cheese']

for requested_topping in requested_toppings:
    if requested_topping == 'green peppers':
        print("Sorry, we are out of green peppers right now.")
    else:
        print(f"Adding {requested_topping}.")

print("Finished making your pizza!")

print('\n11.')

requested_toppings = []

if requested_toppings:      # false
    for requested_topping in requested_toppings:
        print(f"Adding {requested_topping}.")
        print("\nFinished making your pizza!")
else:
    print("Are you sure you want a plain pizza?")

print('\n12.')

available_toppings = ['mushrooms', 'olives', 'green peppers', 
                      'pepperoni', 'pineapple', 'extra cheese']
requested_toppings = ['mushrooms', 'french fries', 'extra cheese']

for requested_topping in requested_toppings:
    if requested_topping in available_toppings:
        print(f'Adding {requested_topping}.')
    else:
        print(f"Sorry, we don't have {requested_topping}.")

print('Finished making your pizza.')

print('\n13.')

current_users = ['eric', 'willie', 'admin', 'erin', 'Ever']
new_users = ['sarah', 'Willie', 'PHIL', 'ever', 'Iona']

current_users_lower = [user.lower() for user in current_users]

for user in new_users:
    if user.lower() in current_users_lower:
        print(f'{user} is already taken.')
    else:
        print(f'{user} is available.')

