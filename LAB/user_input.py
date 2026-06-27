# Module

numbers = []


def store_value():
    ''' Function to store user input value.'''
    num_one = input("Enter number 1 : ")
    numbers.append(num_one)

    num_two = input("Enter number 2 : ")
    numbers.append(num_two)


def get_value():
    ''' Function to get values in the form of list.'''
    return numbers
