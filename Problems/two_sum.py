
# =====================================================
# Problem statement: Two Sum
# https://leetcode.com/problems/two-sum?envType=problem-list-v2&envId=array
# https://neetcode.io/problems/two-integer-sum/question?list=neetcode150

# =====================================================
# Brute-force solution.
# Refer: https://drive.google.com/file/d/1q1ONJTs6GNXkzM7dgLoVBf4MyMSBEWni/view?usp=sharing
# Time complexity: O(n * n)
# =====================================================

""" class Solution:
    def twoSum(self, nums, target):
        n = len(nums)

        # Iterate through entire loop.
        for i in range(n):
            for j in range(i+1, n):
                sum = nums[i] + nums[j]
                if sum == target:
                    return [i, j]


nums = [1000, -991, 500, 200]
target = 9

s = Solution()
result = s.twoSum(nums, target)
print(result) """

# =====================================================
# Solution using two loop and dictionary.
# Time complexity: O(n)
# =====================================================

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        idx_dict = {}  # val -> index

        for i, num in enumerate(nums):
            idx_dict[num] = i

        for i, num in enumerate(nums):
            diff = target - num
            if diff in idx_dict and idx_dict[diff] != i:
                return [i, idx_dict[diff]]

# =====================================================
# Solution using one loop and dictionary.
# Time complexity: O(n)
# =====================================================

class Solution:
    def twoSum(self, nums: list[int], target: int):
        idx_dict = {}  # val -> value

        for i in range(len(nums)):
            difference = target - nums[i]

            if difference in idx_dict.keys():
                return [idx_dict[difference], i]  
            else:
                idx_dict[nums[i]] = i  

nums = [2, 7, 11, 15]
target = 9

s = Solution()
result = s.twoSum(nums, target)
print(result)

# =====================================================
# Solution using one loop and dictionary.
# Time complexity: O(n)
# =====================================================
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        idx_dict = {}  # index_dictionary
        for i in range(len(nums)):
            difference = target - nums[i]
            index = idx_dict.get(difference)

            if index is not None:
                return [index, i]
            else:
                idx_dict[nums[i]] = i

nums = [2, 7, 11, 15]
target = 9

s = Solution()
result = s.twoSum(nums, target)
print(result)