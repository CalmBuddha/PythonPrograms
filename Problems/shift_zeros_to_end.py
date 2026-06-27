# ===================================================
# Question - Shift all zeros in the array to the last position
# ===================================================

# ===================================================
# Solution 1 (Not efficient)
#
# Time complexity of this solution: O(n * n)
# https://drive.google.com/file/d/1FICFwmY0dvI2fYNq6DzCjLD6FDr0L8DW/view?usp=sharing
#
# ===================================================

nums = [5, 13, 0, 8, 0, 7, 0, 12, 15]  # 9
n = len(nums)
zero_count = 0

for i in range(n):
    if nums[i] == 0:
        zero_count += 1

while 0 in nums:
    nums.remove(0)

nums.extend([0] * zero_count)
print(nums)

# ===================================================
# Solution 2 (Not efficient)
# Using logic of bubble sort
#
# Time Complexity: O(n * n)
# Because of nested loop
# ===================================================

nums = [5, 13, 0, 8, 0, 7, 0, 12, 15]  # 9
n = len(nums)

for i in range(n - 1):
    for j in range(n - 1 - i):
        if nums[j] == 0 and nums[j+1] != 0:
            nums[j], nums[j+1] = nums[j+1], nums[j]

print(nums)

# ===================================================
# Solution 3 (Efficient)
#
# Using two pointers:
# i - Iterate over entire unsorted list
# j - Tracks where next non-zero element should be placed
#
# Time complexity of this solution: 
# O(n) + O(n) = O(n)
# https://drive.google.com/file/d/1GLBYvORIF95a4NqS26hSKRgTS4FNCJzo/view?usp=sharing
# ===================================================

nums = [5, 13, 0, 8, 0, 7, 0, 12, 15] # 9
n = len(nums)
j = 0

for i in range(n):
    if nums[i] != 0:
        nums[j] = nums[i]
        j += 1

while j < n:
    nums[j] = 0
    j += 1

print(nums)
