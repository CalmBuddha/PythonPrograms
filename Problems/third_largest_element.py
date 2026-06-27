
# ===========================================
# Question: Find third largest element from the array.
#
# Time complexity of this solution: 
# O(n log n) + O(n)
# https://drive.google.com/file/d/1vjx_u6SIi6edHaK6EhuPvINqnNETVghR/view?usp=sharing
# ===========================================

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