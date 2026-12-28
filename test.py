# import pydoc
# pydoc.pager = print
# help(max)

# ===============================================

nums = [5, 13, 0, 8, 0, 7, 0, 12, 15]

# i - Pointer to traverse entire list
# j - Pointer to where next non-zero number will be stored

nums_len = len(nums)  # nums_length
j = 0
for i in range(nums_len):
    if nums[i] != 0:
        nums[j] = nums[i]
        j += 1

while j < nums_len:
    nums[j] = 0
    j += 1

print(nums)

