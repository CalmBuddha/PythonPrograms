
# ===============================================================
# Array
#
# - Type code: https://docs.python.org/3/library/array.html
#
# - Array is homogenous meaning it stores elements of only
#   one specific primitive data type.
#   Ex - only integers or only floats.
#
# - It is more memory-efficient and sometimes faster
#   than Python lists for numerical data.
# ===============================================================

from array import array

numbers = array("i", [1, 2, 3, 4])
print(numbers)      # array('i', [1, 2, 3, 4])
print(numbers[1])   # 2

numbers.append(5)
print(numbers)  # array('i', [1, 2, 3, 4, 5])

numbers.pop()
print(numbers)  # array('i', [1, 2, 3, 4])
