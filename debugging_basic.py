# Press F9 to create breakpoint.
# Press F5 to start debugging.
# Press F10 to step over (move to the next line of code).
# Press F11 to step into a function.
# Press Shift + F11 to step out of a function.


def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total


print("Start")
print(multiply(1, 2, 3))
