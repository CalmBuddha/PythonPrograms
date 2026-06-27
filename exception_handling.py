# ========================================================
# Exception Handling
# Exception hierarchy: https://docs.python.org/3/library/exceptions.html
# ========================================================


from timeit import timeit


print('\n1. ----------------------')


""" 
try:
    age = int(input("Enter your age: "))
except ValueError as err:
    print(err)
else:
    print("No exceptions were thrown.") 
"""


print('\n1.1 ----------------------')


""" 
try:
    age = int(input("Enter your age: "))
except ValueError:
    print("You didn't enter a valid age.")
else:
    print("No exceptions were thrown.") 
"""


print('\n2. ----------------------')


""" 
try:
    age = int(input("Enter your age: "))
    xfactor = 10 / age
except ValueError:
    print("You didn't enter a valid age.")
except ZeroDivisionError:
    print("You didn't enter a valid age.")
else:
    print("No exceptions were thrown.") 
"""


print('\n2.1 ----------------------')


""" 
try:
    age = int(input("Enter your age: "))
    xfactor = 10 / age
except (ValueError, ZeroDivisionError):
    print("You didn't enter a valid age.")
else:
    print("No exceptions were thrown.")
 """


print('\n3. ----------------------')


""" 
try:
    file = open('sample.txt')
    age = int(input("Enter your age: "))
except ValueError:
    print("You didn't enter a valid age.")
else:
    print("No exceptions were thrown.")
finally:
    file.close()
 """


print('\n4. ----------------------')


# Custom exception
""" 
class InvalidAge(Exception):
    pass


def calculate_xfactor(age):
    if age <= 0:
        raise InvalidAge("Age cannot be 0 or less.")
    else:
        return 10 / age

try:
    calculate_xfactor(-1)
except InvalidAge as err:
    print(err) 
"""


print('\n5. ----------------------')


# Computional cost of raising an exception.
code1 = """
def calculate_xfactor(age):
    if age <= 0:
        raise ValueError("Age cannot be 0 or less.")
    else:
        return 10 / age

try:
    calculate_xfactor(-1)
except ValueError as err:
    pass 
"""

code2 = """
def calculate_xfactor(age):
    if age <= 0:
        return None
    else:
        return 10 / age

xfactor = calculate_xfactor(-1)
if xfactor == None:
    pass
"""

# Calculate the time taken to execute the given code 10,000 times
print(timeit(code1, number=10_000))  # 0.002118699951097369
print(timeit(code2, number=10_000))  # 0.0007603000849485397
