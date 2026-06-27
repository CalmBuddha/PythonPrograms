
# ==============================================================
# input() function
#
# When you use the input() function, Python interprets
# everything the user enters as a string.
# ==============================================================

prompt = "If you share your name, we can personalize the messages you see."
prompt += "\nWhat is your first name? "

name = input(prompt)
print(f"Hello! {name}.")

print('\n2. ----------------------')

# Converting string to integer.
age = input("How old are you? ")
age = int(age)

if age > 18:
    print("You can vote.")
else:
    print("You can't vote.")

# ==============================================================

# While loop
current_number = 1
while current_number <= 5:
    print(current_number)
    current_number += 1

# ==============================================================

prompt = "\nI will repeat whatever you type."
prompt += "\nEnter 'quit' if you want to quit program: "

user_input = ''
while user_input != 'quit':
    user_input = input(prompt)

    if user_input != 'quit':
        print(user_input)

# ==============================================================

prompt = "\nI will repeat whatever you type."
prompt += "\nEnter 'quit' if you want to quit program: "

active = True
while active:
    user_input = input(prompt)

    if user_input != 'quit':
        print(user_input)
    else:
        active = False

# ==============================================================

# Using break to exit a loop.

# You can use the break statement in any of Python’s
# loops. For example, you could use break to quit a
# for loop that’s working through a list or a dictionary.

prompt = "\nPlease enter the name of a city you have visited:"
prompt += "\n(Enter 'quit' when you are finished.) "

while True:
    city = input(prompt)

    if city == 'quit':
        break
    else:
        print(f"I'd love to go to {city.title()}!")

# ==============================================================

# Using continue in a loop.

# Use the continue statement to return to the
# beginning of the loop, based on the result
# of a conditional test.

current_number = 0

while current_number < 10:
    current_number += 1
    if current_number % 2 == 0:
        continue

    print(current_number)

# ==============================================================

# While loop with lists and dictionaries.
unconfirmed_users = ['alice', 'brian', 'candace']
confirmed_users = []

while unconfirmed_users:
    current_user = unconfirmed_users.pop()

    print(f"Verifying user: {current_user.title()}")
    confirmed_users.append(current_user)

print("\nThe following users have been confirmed:")
for confirmed_user in confirmed_users:
    print(confirmed_user.title())

# ==============================================================

# Removing all instances of specific values from a list.
pets = ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
print(pets)

while 'cat' in pets:
    pets.remove('cat')

print(pets)

# ==============================================================

# Filling a dictionary with user input.

responses = {}
polling_active = True

while polling_active:
    name = input("\nWhat is your name? ")
    response = input("Which mountain would you like to climb someday? ")

    responses[name] = response

    repeat = input("Would you like to let another person respond? (yes/ no) ")
    if repeat == 'no':
        polling_active = False

print("\n--- Poll Results ---")
for name, response in responses.items():
    print(f"{name.title()} would like to climb {response.title()}.")

# ==============================================================

sandwich_orders = [
    'pastrami', 'veggie', 'grilled cheese', 'pastrami',
    'turkey', 'roast beef', 'pastrami']
finished_sandwiches = []

print("I'm sorry, we're all out of pastrami today.")
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

print("\n")
while sandwich_orders:
    current_sandwich = sandwich_orders.pop()

    print(f"I'm working on your {current_sandwich} sandwich.")
    finished_sandwiches.append(current_sandwich)

print("\n")
for sandwich in finished_sandwiches:
    print(f"I made a {sandwich} sandwich.")

# ==============================================================
# Store multiple values entered by the user.
# ==============================================================

a, b, c = input("Enter three values seperated by space: ").split()
print(a, b, c)

nums = input("Enter many values seperated by comma: ").split(',')
print(nums)
