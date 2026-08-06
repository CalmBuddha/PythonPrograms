# ================================================================
# Numpy array
#
# - Refer:
#   https://drive.google.com/file/d/1RL_svnyXCDYWYj9zHNPI510NrnnK85lX/view?usp=sharing
#
# - Array Computing:
#   https://drive.google.com/file/d/1ZY7mSdwz_lX91mLa5GtlB6SxnhT3aZQo/view?usp=sharing
#
# - np.array():
#   https://drive.google.com/file/d/1uRCOb2_trs7u9chB15ruVhisaac1kocL/view?usp=sharing
#
# - np.array - It is the fundamental function in NumPy used
#   to create arrays. It converts Python lists, tuples,
#   or other sequences into NumPy arrays.
#
# - Numpy array are homogeneous.
#
# - Syntax: np.array(object, dtype=None)
#
# ================================================================

import numpy as np

# Numpy array from list
a = np.array([10, 20, 30])
print(a)  # [10 20 30]

# Numpy array from tuple
arr4 = np.array((10, 20, 30))
print(arr4)  # [10 20 30]

# Numpy array convert all element to float.
a = np.array([1, 2, 3.5])
print(a)  # [1.  2.  3.5]

# ================================================================

# Creating 1D numpy array from list.
arr1 = np.array([1, 2, 3, 4, 5])
print(arr1)  # [1 2 3 4 5]

# Creating 2D numpy array from nested list.
arr2 = np.array([[1, 2, 3],
                 [4, 5, 6]])
print(arr2)
# [[1 2 3]
#  [4 5 6]]

# Creating 3D numpy array from nested list.
# Can be considered as stack of 2D numpy array.
arr5 = np.array([[[1, 2],
                  [3, 4]],

                 [[5, 6],
                  [7, 8]]
                 ])
print(arr5)
print()
# [[[1 2]
# [3 4]]
# [[5 6]
# [7 8]]]

# ================================================================

# Numpy array with specified data type.
arr3 = np.array([1, 2, 3], dtype=float)
print(arr3)  # [1. 2. 3.]

# Show shape of an numpy array.
arr = np.array([1, 2, 3, 4, 5])
print('Shape: ', arr.shape)  # (5, )

arr = np.array([[1, 2, 3],
                [4, 5, 6]])
print('Shape: ', arr.shape)  # (2, 3)

arr = np.array([[[1, 2],
                 [3, 4]],

                [[5, 6],
                 [7, 8]],

                [[9, 10],
                 [11, 12]]
                ])

print('Shape: ', arr.shape)  # (3, 2, 2)

print()

# Show type of numpy array.
arr = np.array([1, 2, 3])
print(type(arr))  # <class 'numpy.ndarray'>

# ================================================================

# numpy.reshape() - It changes the shape of an existing numpy array without
# changing its data. It returns a view if possible, else a copy.

# Refer:
# https://drive.google.com/file/d/1FVEsykqjo1AwoN3capGmqWE1bb0bfwoz/view?usp=sharing

arr = np.arange(6)  # [0 1 2 3 4 5]
reshaped_arr = np.reshape(arr, (2, 3))  # 2 * 3 = 6
print(reshaped_arr)
# [[0 1 2]
#  [3 4 5]]

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
reshaped_arr = arr.reshape(3, 3)
print(reshaped_arr)
# [[1 2 3]
#  [4 5 6]
#  [7 8 9]]

arr = np.array([[1, 2, 3],
                [4, 5, 6]])
print(arr.reshape(6, 1))
# [[1]
#  [2]
#  [3]
#  [4]
#  [5]
#  [6]]

# Automatic dimension with -1.
arr = np.arange(12)         # [0 1 2 3 4 5 6 7 8 9 10 11]
print(arr.reshape(3, -1))   # NumPy calculates columns automatically
# [[ 0  1  2  3]
#  [ 4  5  6  7]
#  [ 8  9 10 11]]

# ================================================================

# flatten() is a method that returns a copy of the array collapsed
# into one dimension (1D array), regardless of the original shape.

# Refer:
# https://drive.google.com/file/d/1njfb42hQe3DUjle-aG8q8cD_eJZ5t2mK/view?usp=sharing

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

print(arr.flatten())  # [1 2 3 4 5 6]

# ================================================================

# .ravel() is a NumPy array method that converts a multi-dimensional array
# into a one-dimensional (1D) array.

# Unlike .flatten(), .ravel() usually returns a view of the original array,
# making it more memory efficient.

# Refer:
# https://drive.google.com/file/d/1QCb3cmhK1I7kE4aCctLD91q9bm4tmrW6/view?usp=sharing

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(type(arr))     # <class 'numpy.ndarray'>
print(arr.ravel())   # [10 20 30 40 50 60 70 80 90]

# ================================================================

# transpose() - It is used to reverse or permute the axes of numpy array.
# For a 2D numpy array, it flips rows ↔ columns.

# Syntax: numpy.transpose(array, axes=None)

# Refer:
# https://drive.google.com/file/d/1J9UTzc8NKx1_ABbM3hTju0pL9yM5KjsS/view?usp=sharing

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

print("Transpose:\n", arr.transpose(arr))
# [[1 4]
#  [2 5]
#  [3 6]]

# Shorthand
print(arr.T)
#  [[1 4]
#  [2 5]
#  [3 6]]

# Select first row from transposed array.
print(arr.T[0])  # [1 4]

# ================================================================

# Accessing elements from multi-dimensional numpy array.

# Accessing 3D numpy array:
# https://drive.google.com/file/d/1eAAgBp1OZA86Tkqy0Z3VxtOuG9i5l7yS/view?usp=sharing

# 2D numpy array
arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

# Accessing single element.
print(arr[1, 2])  # 6
print(arr[1][2])  # 6

# Accessing whole row.
print(arr[0])   # [1 2 3]
print(arr[2])   # [7 8 9]

# Accessing whole column.
print(arr[:, 0])   # [1 4 7]
print(arr[:, 2])   # [3 6 9]

# 3D numpy array
arr = np.array([[[1, 2, 3],
                [4, 5, 6]],

                [[7, 8, 9],
                [10, 11, 12]]
                ])

# Accessing single element.
print(arr[0, 1, 1])  # 5 (block 0, row 1, column 1)
print(arr[1, 0, 0])  # 7 (block 1, row 0, column 0)

# Accessing whole block.
print(arr[0])
# [[1 2 3]
# [4 5 6]]

# Accessing whole row.
print(arr[0, 1])  # [4 5 6] (block 0, row 1)

# Accessing whole column.
print(arr[0, :, 2])  # [3 6] (block 0, all rows, column 2)

# ================================================================

# .flat attribute

# .flat is a NumPy array attribute that provides a 1-dimensional iterator
# over all elements of an array, even if the original array has
# multiple dimensions.

arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

for value in arr.flat:
    print(value, end=" ")
# 10 20 30 40 50 60

# ================================================================

# Conditional selection in numPy array.
# Boolean Indexing

# Refer:
# https://drive.google.com/file/d/1ZkqY--KAYsILu2Bwwb7kbCEG-s8EGCqP/view?usp=sharing

arr = np.array([10, 20, 30, 40, 50])
condition = arr > 25
print("Condition mask: ", condition)        # [False False  True  True  True]
print("Filtered value: ", arr[condition])   # [30 40 50]

print(arr[arr > 25])  # [30 40 50]

# Multiple conditions
condition = (arr > 15) & (arr < 45)
print(arr[condition])  # [20 30 40]

arr2d = np.array([[5, 10, 15],
                  [20, 25, 30],
                  [35, 40, 45]])

print(arr2d[arr2d > 25])    # [30 35 40 45]

# ================================================================

arr = np.array([10, 20, 30, 40, 50])
cond = arr > 25

print("Mask (arr > 25):", cond)     # [False False  True  True  True]
print("Not Mask (~mask):", ~cond)   # [ True  True False False False]

print("Values > 25:", arr[cond])    # [30 40 50]
print("Values <= 25:", arr[~cond])  # [10 20]

# ================================================================

# Slicing

# 1D array
arr = np.array([1, 2, 3, 4, 5, 6, 7])
print(arr[2:5])     # [3 4 5]
print(arr[:5])      # [1 2 3 4 5]
print(arr[5:])      # [6 7]
print(arr[1:5:2])   # [2 4]
print(arr[::-1])    # Reverse - [7 6 5 4 3 2 1]

# 2D array
arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

# From row 0-1 and columns 1-2
print(arr[0:2, 1:3])
print()
# [[2 3]
#  [5 6]]

print(arr[::-1])  # Reverse row
print()
# [[7 8 9]
#  [4 5 6]
#  [1 2 3]]

print(arr[:, ::-1])  # Reverse column
print()
# [[3 2 1]
#  [6 5 4]
#  [9 8 7]]

print(arr[::-1, ::-1])  # Complete reverse
# [[9 8 7]
#  [6 5 4]
#  [3 2 1]]

# Slicing an array returns a view of the original array, not a copy.
arr = np.array([1, 2, 3, 4, 5])
arr_sliced = arr[0:3]
print('Original Array =', arr)
print('Sliced Array =', arr_sliced)

arr_sliced[:] = 2
print('Original Array =', arr)
print('Sliced Array =', arr_sliced)


# ================================================================

# np.arange() - Create numpy arrays with evenly
# spaced numbers within a specified range.

# Syntax: numpy.arange(start, stop, step, dtype=None)

# It is similar to range().

# Refer:
# https://drive.google.com/file/d/1AuTTM4hG5xMfYtsb8L0opExZxcDoB8QM/view?usp=sharing


print(np.arange(5))                  # [0 1 2 3 4]
print(np.arange(2, 8))               # [2 3 4 5 6 7]
print(np.arange(1, 10, 2))           # [1 3 5 7 9]
print(np.arange(0, 2, 0.5))          # [0.  0.5 1.  1.5]
print(np.arange(1, 6, dtype=float))  # [1. 2. 3. 4. 5.]


# ================================================================

# np.linspace() - Create numpy array with evenly
# spaced numbers within a specified range,
# including the start and the end value.

# Syntax:
# numpy.linspace(start, stop, num=50, endpoint=True, retstep=False, dtype=None)

# Refer:
# https://drive.google.com/file/d/1XSr1kRMma66vgeTXP1VHPV03RAQEYxD1/view?usp=sharing

# Give 50 numbers ranging from 1 to 10.
arr1 = np.linspace(1, 10, 50)
print(arr1)

# Give 50 numbers ranging from 0 to 1.
arr2 = np.linspace(0, 1, 50)
print(arr2)

# Excluding the endpoint
arr3 = np.linspace(0, 10, 50, endpoint=False)
print(arr3)

# With integer dtype
arr4 = np.linspace(1, 20, 50, dtype=int)
print(arr4)

# ================================================================

# np.zeros() - It creates a NumPy array filled with zeros.

# Syntax:
# np.zeros(shape, dtype=float)

# Refer:
# https://drive.google.com/file/d/1zbcEB8q-y5M-LSdrI5lerUQbIIDjCmWC/view?usp=sharing

# 1D array of zeros
arr1 = np.zeros(5)
print(arr1)
# [0. 0. 0. 0. 0.]

# 2D array of zeros
arr2 = np.zeros((3, 4))
print(arr2)
# [[0. 0. 0. 0.]
#  [0. 0. 0. 0.]
#  [0. 0. 0. 0.]]

# With integer data type
arr3 = np.zeros((2, 3), dtype=int)
print(arr3)
# [[0 0 0]
#  [0 0 0]]

# ================================================================

# np.full() - It is used to create a numpy array of a given shape,
# filled with a specific value.

# Syntax:
# np.full(shape, fill_value, dtype=None)

# Refer:
# https://drive.google.com/file/d/1QNDGjHGwXzOeF2C4_bde88R-7oBT2kYo/view?usp=sharing

# 1D array filled with 7
arr1 = np.full(5, 7)
print(arr1)
# [7 7 7 7 7]

# 2D array filled with 9
arr2 = np.full((3, 4), 9)
print(arr2)
# [[9 9 9 9]
#  [9 9 9 9]
#  [9 9 9 9]]

# 2D array with float values
arr3 = np.full((2, 3), 3.14)
print(arr3)
# [[3.14 3.14 3.14]
#  [3.14 3.14 3.14]]

# With specific dtype
arr4 = np.full((2, 2), 1, dtype=float)
print(arr4)
# [[1. 1.]
#  [1. 1.]]

# 3D array filled with -1
arr5 = np.full((2, 2, 2), -1)
print(arr5)
# [[[-1 -1]
#   [-1 -1]]

#  [[-1 -1]
#   [-1 -1]]]

# ================================================================

# np.eye() - creates a 2D numpy array with ones
# on the diagonal and zeros elsewhere.

# Syntax:
# np.eye(N, M=None, k=0, dtype=float)

# Refer:
# https://drive.google.com/file/d/1SiTuXDH4HjPJ5EBpkzPRBboKAogP7pZU/view?usp=sharing

# 3x3 identity matrix
print(np.eye(3))
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]

# 4x5 matrix (not square)
print(np.eye(4, 5))
# [[1. 0. 0. 0. 0.]
#  [0. 1. 0. 0. 0.]
#  [0. 0. 1. 0. 0.]
#  [0. 0. 0. 1. 0.]]

# Example 3: Ones on diagonal above the main one (k=1)
print(np.eye(4, k=1))
# [[0. 1. 0. 0.]
#  [0. 0. 1. 0.]
#  [0. 0. 0. 1.]
#  [0. 0. 0. 0.]]

# Integer type
print(np.eye(3, dtype=int))
# [[1 0 0]
#  [0 1 0]
#  [0 0 1]]

# ================================================================

# np.random.rand() - It generates an numpy array of random numbers
# uniformly distributed between 0 and 1.

# Single random number (between 0 and 1)
print(np.random.rand())
# 0.3745401188473625

# 1D numpy array with 5 random numbers
print(np.random.rand(5))
# [0.12 0.89 0.45 0.67 0.34]

# 2D numpy array (3x4) of random numbers
print(np.random.rand(3, 4))
# [[0.23 0.56 0.87 0.45]
#  [0.91 0.12 0.67 0.78]
#  [0.44 0.99 0.31 0.55]]

# 3D array (2x2x3)
print(np.random.rand(2, 2, 3))
# [[[0.2913056  0.36379787 0.12462425]
#  [0.92495829 0.82869045 0.61624838]]
# [[0.04968035 0.44906742 0.5007439]
#  [0.49390057 0.84655184 0.95151263]]]

# ================================================================

# np.random.randint() - Generates random integers within a specified range.
print(np.random.randint(10, 20))  # 20 is excluded

# 2D numpy array of random integers between 1 and 100.
print(np.random.randint(1, 100, size=(3, 3)))
# [[41 67 99]
#  [85 14 78]
#  [28 25 29]]

# 3D numpy array of random integers between 1 and 100.
print(np.random.randint(1, 100, (2, 2, 3)))
# [[[64 83 85]
#  [10 95 33]]

# [[93 69 19]
#  [ 2 25 53]]]

# ================================================================

# np.random.choice() - Selects random elements from a given array.
arr = np.array([10, 20, 30, 40, 50])
print(np.random.choice(arr))

# Randomly choose 3 elements from the array.
print(np.random.choice(arr, size=3))

# ================================================================

# np.random.normal() - This function generates random numbers
# from a normal (Gaussian) distribution.

# Refer:
# https://drive.google.com/file/d/1I-iJ5wDxd5zzE8ZAXZKS8P3va6ZZ0_pd/view?usp=sharing

print(np.random.normal(loc=0, scale=1, size=1))

# 2D numpy array from normal distribution.
print(np.random.normal(loc=0, scale=1, size=(4, 4)))

# ================================================================

# np.random.shuffle() - It randomly shuffles (reorders) the elements
# of an array in-place (it modifies the original array, doesn’t
# return a new one).

# Refer:
# https://drive.google.com/file/d/1YlGTO7cY1tqFPxrQsngZ6EuyHS-AKmg7/view?usp=sharing

arr = np.array([1, 2, 3, 4, 5])
np.random.shuffle(arr)
print(arr)

# ================================================================

# np.random.seed() - The np.random.seed() function is used to set the
# seed for NumPy’s random number generator. A seed ensures that every
# time you run your code, the "random" numbers generated are the same
# (reproducible results).

"""
np.random.seed(42)
print(np.random.randint(1, 10, 5))

np.random.seed(42)
print(np.random.randint(1, 10, 5))
"""

# ================================================================

# np.random.randn() - It generates random numbers from the standard normal
# distribution where mean = 0 & standard deviation = 1.

print(np.random.randn())

# Generates 5 numbers from standard normal distribution.
print(np.random.randn(5))

# 2D numpy array
print(np.random.randn(2, 3))

# ================================================================

# Aggregation function - It helps to summarize data by reducing
# a numpy array into a single value (or along an axis).

# Refer:
# https://drive.google.com/file/d/1NOgF6qLwYMEKbC7jKIdbigW46G0eZ1bm/view?usp=sharing

"""
a = np.array([7, 5, 3, 1, 8, 2, 3, 6, 11, 5, 2,
              9, 10, 2, 5, 3, 7, 8, 9, 3, 1, 9, 3])

print('Min = ', a.min())
print('ArgMin = ', a.argmin())
print('Max = ', a.max())
print('ArgMax = ', a.argmax())
print('Sum = ', a.sum())
print('Mean = ', a.mean())
print('Std = ', a.std())
"""

arr = np.array([7, 5, 3, 1, 8, 2, 3, 6, 11, 5, 2,
                9, 10, 2, 5, 3, 7, 8, 9, 3, 1, 9, 3])

print(np.min(arr))
print(np.argmin(arr))
print(np.max(arr))
print(np.argmax(arr))
print(np.sum(arr))
print(np.mean(arr))
print(np.median(arr))
print(np.var(arr))
print(np.std(arr))
print(np.cumsum(arr))
print(np.cumprod(arr))

# ================================================================

# Aggregation along axis.

# 2D numpy array
arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]]
               )

print(np.sum(arr, axis=0))         # Sum along columns [12, 15, 18]
print(np.sum(arr, axis=1))         # Sum along rows [6 15 24]
print(np.max(arr, axis=0))         # Max along columns [7 8 9]
print(np.max(arr, axis=1))         # Max along rows [3 6 9]
print(np.mean(arr, axis=0))        # Mean along columns [4. 5. 6.]
print(np.mean(arr, axis=1))        # Mean along rows [2. 5. 8.]

# ================================================================

# Basic Arithmetic operations within numpy array.

# A scaler is just a number.
# Arithmetic Operations with Scalars: When you perform arithmetic between
# a numpy array and a scalar, the operation is applied element-wise.

# Arithmetic Operations with Matrices: When you perform
# arithmetic between two arrays (matrices) of the same
# shape, the operation is done element-wise.

# 2D numpy array
arr1 = np.array([[1, 2, 3],
                 [1, 2, 3],
                 [1, 2, 3]])

arr2 = np.array([[4, 5, 6],
                 [4, 5, 6],
                 [4, 5, 6]])

# Addition with Scalar
arradd1 = arr1 + 2
print('Addition with Scalar:')
print(arradd1)
# [[3 4 5]
#  [3 4 5]
#  [3 4 5]]

# Addition with Matrix
arradd2 = arr1 + arr2
print('Addition with Matrix:')
print(arradd2)
# [[5 7 9]
#  [5 7 9]
#  [5 7 9]]

# Subtraction with Scalar
arrsub1 = arr1 - 2
print('Subtraction with Scalar:')
print(arrsub1)
# [[-1  0  1]
#  [-1  0  1]
#  [-1  0  1]]

# Subtraction with Matrix
arrsub2 = arr1 - arr2
print('Subtraction with Matrix:')
print(arrsub2)
# [[-3 -3 -3]
#  [-3 -3 -3]
#  [-3 -3 -3]]

# Division with Scalar
arrdiv1 = arr1 / 2
print('Division with Scalar:')
print(arrdiv1)
# [[0.5 1.  1.5]
#  [0.5 1.  1.5]
#  [0.5 1.  1.5]]

# Division with Matrix
arrdiv2 = arr1 / arr2
print('Division with Matrix:')
print(arrdiv2)
# [[0.25 0.4  0.5 ]
#  [0.25 0.4  0.5 ]
#  [0.25 0.4  0.5 ]]

# Multiplication with Scalar
arrmul1 = arr1 * 3
print('Multiplication with Scalar:')
print(arrmul1)
# [[3 6 9]
#  [3 6 9]
#  [3 6 9]]

# Multiplication with Matrix
arrmul2 = arr1 * arr2
print('Multiplication with Matrix:')
print(arrmul2)
# [[ 4 10 18]
#  [ 4 10 18]
#  [ 4 10 18]]

# Modulus with Scalar
arrmod1 = arr1 % 2
print('Modulus with Scalar:')
print(arrmod1)
# [[1 0 1]
#  [1 0 1]
#  [1 0 1]]

# Exponentiation with Scalar
arrexp1 = arr1 ** 2
print('Exponentiation with Scalar:')
print(arrexp1)
# [[1 4 9]
#  [1 4 9]
#  [1 4 9]]

# Using Universal Functions (ufuncs)
print('Square Root:')
print(np.sqrt(arr1))
# [[1.         1.41421356 1.73205081]
#  [1.         1.41421356 1.73205081]
#  [1.         1.41421356 1.73205081]]

print('Exponential:')
print(np.exp(arr1))
# [[ 2.71828183  7.3890561  20.08553692]
#  [ 2.71828183  7.3890561  20.08553692]
#  [ 2.71828183  7.3890561  20.08553692]]

print('Natural Logarithm:')
print(np.log(arr1 + 1))  # Adding 1 to avoid log(0) which is undefined
# [[0.69314718 1.09861229 1.38629436]
#  [0.69314718 1.09861229 1.38629436]
#  [0.69314718 1.09861229 1.38629436]]

# ================================================================

# np.matmul() - It is used for matrix multiplication.

# Refer:
# https://drive.google.com/file/d/1EE2pM--OfMBFnYpcoEREPNm2KWWrraF0/view?usp=sharing

# 1D numpy array
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

result = np.matmul(x, y)
print(result)  # 32

# 2D numpy array
A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

C = np.matmul(A, B)
print(C)
# [[19 22]
#  [43 50]]

# ================================================================

# np.dot() - It is used for matrix multiplication.

# Refer:
# https://drive.google.com/file/d/1s74tFnFZ9D0W_kaDfR7M1yELKkd5iNkt/view?usp=sharing

# 1D numpy array
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

result = np.dot(x, y)
# result = x.dot(y)
print(result)  # 32

# 2D numpy array
A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

C = np.dot(A, B)
print(C)
# [[19 22]
#  [43 50]]

# ================================================================

# @ operator - It is used for matrix multiplication.

# Refer:
# https://drive.google.com/file/d/1mG0aj31Z5_EBE6J5-5SfhZwoPFzypGOB/view?usp=sharing

# 1D numpy array
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

result = x @ y
print(result)  # 32

# 2D numpy array
A = np.array([[1, 2],
              [3, 4]])
B = np.array([[5, 6],
              [7, 8]])

C = A @ B
print(C)
# [[19 22]
#  [43 50]]

# ================================================================

# np.sort() - Returns a new sorted array copy.

# Syntax:
# np.sort(array, axis=1, kind='quicksort')

# Refer:
# https://drive.google.com/file/d/1pUVGWxkhPLcyhcG2wRUkP8pZiMn7Jdw3/view?usp=sharing

# Sorting numpy 1D array
arr = np.array([3, 1, 4, 1, 5, 9])
sorted_arr = arr.sort(arr)
print(sorted_arr)   # [[1 1 3 4 5 9]]

# Sorting numpy 2D array (column-wise)
arr = np.array([[15, 8, 10],
                [9, 7, 8]])

print(np.sort(arr, axis=0))
# [[ 9  7  8]
#  [15  8 10]]

# Sorting numpy 2D array (row-wise)
arr = np.array([[3, 1, 2],
                [9, 7, 8]])

print(np.sort(arr, axis=1))
# [[1 2 3]
#  [7 8 9]]

# Sorting entire array (flattened)
arr = np.array([[3, 1, 2],
                [9, 7, 8]])

print(np.sort(arr, axis=None))  # [1 2 3 7 8 9]

# kind - sorting algorithm
arr = np.array([[3, 1, 2],
                [9, 7, 8]])

print(np.sort(arr, axis=1, kind='quicksort'))

# ================================================================

# Structured array = It is like a table (similar to a database table
# or a Pandas DataFrame). Each element of the array can have multiple
# fields with different data types.

# Refer:
# https://drive.google.com/file/d/19-iVLMG5B0THCN38BImePX2Ic9DADbVG/view?usp=sharing

structured_arr = np.array([
    (1, 'apple'),
    (2, 'banana'),
    (1, 'orange')
], dtype=[('number', 'i4'), ('fruit', 'U10')])

print(structured_arr)            # [(1, 'apple') (2, 'banana') (3, 'orange')]
print(structured_arr['number'])  # [1 2 1]
print(structured_arr['fruit'])   # ['apple' 'banana' 'orange']
print(structured_arr[0])         # (1, 'apple')

# Sort structured array.
print(np.sort(structured_arr, order='number'))
# [(1, 'apple') (1, 'orange') (2, 'banana')]

# If two numbers are equal, it sorts by "fruit" as a secondary key.
print(np.sort(structured_arr, order=['number', 'fruit']))
# [(1, 'apple') (1, 'orange') (2, 'banana')]

# ================================================================

# np.where(condition) returns the indices of the elements
# in the array that satisfy the condition.

# Syntax:
# np.where(condition, value_if_true, value_if_false)

arr = np.array([10, 20, 30, 40, 50])
print(np.where(arr > 25))   # (array([2, 3, 4]),)

# Replace values greater than 25 with 0.
print(np.where(arr > 25, 0, arr))   # [10 20  0  0  0]

# ================================================================

# np.intersect1d(arr1, arr2) finds the common elements (intersection)
# between two arrays, and returns the sorted unique values.

arr1 = np.array([1, 2, 2, 3, 4])
arr2 = np.array([2, 2, 4, 6])

print(np.intersect1d(arr1, arr2))  # [2 4]

# ================================================================

arr = np.arange(1, 13).reshape(3, 4)
print("Array:\n", arr)

print("1:", arr.T[0])
print("2:", arr.sum(axis=0))
print("3:", arr[:, ::2])
print("4:", arr[-1, -2])

# ================================================================
