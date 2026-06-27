
from user_input import store_value, get_value

store_value()
numbers = get_value()

num_one = int(numbers[0])
num_two = int(numbers[1])

# Arithmetic operations
result_one = num_one + num_two
result_two = num_one - num_two
result_three = num_one / num_two

print()

print(f"Addition of two numbers : {result_one}")
print(f"Subtraction of two numbers : {result_two}")
print(f"Division of two numbers : {result_three}")
