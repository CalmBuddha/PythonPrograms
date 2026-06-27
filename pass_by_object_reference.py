# Reference - https://drive.google.com/file/d/1nVJNAoo8f4zfz95Sksl6ueS8icBFf1Yc/view?usp=drive_link

# Python does not strictly use pass by value or
# pass by reference. Instead, Python uses
# "pass by object reference"
# (also called "call by sharing").

# The function receives a reference to the object,
# not a copy of the object.

# Whether "pass by object reference mechanism" behaves
# like pass by value or pass by reference depends on
# whether the object is mutable or immutable.

print('\n1. ----------------------')

# Pass by value
# For immutable objects (like int, float, str, tuple),
# you cannot change the object inside the function.

# It behaves like pass by value.


def modify(x):
    x = x + 10
    print("Inside function: ", x)


num = 5
modify(num)
print("Outside function: ", num)  # num unchanged


print('\n2. ----------------------')


# Pass by reference
# For mutable objects (like list, set, dict),
# you can modify the object inside the function,
# and the changes will reflect in the original object.

# This behaves like pass by reference.


def modify(lst):
    lst.append(30)
    print("Inside function: ", lst)


nums = [10, 20]
modify(nums)
print("Outside function: ", nums)  # nums changed
