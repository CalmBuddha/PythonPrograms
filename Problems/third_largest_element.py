# =====================================================================
# Problem: Find third largest element from the array.
#
# Time complexity: O(n log n)
#
# Time complexity:
# https://drive.google.com/file/d/1vjx_u6SIi6edHaK6EhuPvINqnNETVghR/view?usp=sharing
# =====================================================================

nums = [10, 20, 60, 10, 30, 50, 40, 20, 50, 30, 60, 40, 10, 70] 
nums.sort(reverse=True)
print("Sorted array:", nums)

count = 1
n = len(nums)

for i in range(n - 1):
    if count == 3:
        print("Third largest element from the array:", nums[i])
        break

    if nums[i] != nums[i+1]:
        count += 1

# =====================================================================
# Using set.
# Time complexity: O(n log n)
#
# Time complexity explaination:
# https://drive.google.com/file/d/1k5w_PXCV5vLVoGlID8R8VNH5n1bjol6u/view?usp=sharing
# =====================================================================

nums = [10, 20, 60, 10, 30, 50, 40, 20, 50, 30, 60, 40, 10, 70]

uni_nums = set(nums)  # unique_nums
sor_uni_nums = sorted(uni_nums, reverse=True)  # sorted unique nums
print("Third largest number =>", sor_uni_nums[2])

# =====================================================================
# Without using set.
# Time complexity: O(n log n)
# =====================================================================

uni_nums = []  # unique_nums
for num in nums:
    if num in uni_nums:
        continue
    else:
        uni_nums.append(num)

sor_uni_nums = sorted(uni_nums, reverse=True)  # sorted unique nums
print("Third largest number =>", sor_uni_nums[2])
