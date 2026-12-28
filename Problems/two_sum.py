
# =====================================================
# Problem statement: 
# https://leetcode.com/problems/two-sum?envType=problem-list-v2&envId=array

# =====================================================
# Test cases for brute-force solution.
# Refer: https://drive.google.com/file/d/1q1ONJTs6GNXkzM7dgLoVBf4MyMSBEWni/view?usp=sharing
# Time complexity: O(n2)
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
# Solution using dictionary.
# Time complexity: O(n)
# =====================================================


class Solution:
    # nums: list[int] means nums is of type "list" containing "int".
    # target: int means target is of type "int".
    def twoSum(self, nums: list[int], target: int):
        n = len(nums)
        hashmap = {}

        # Iterate through entire loop.
        for i in range(n):
            complement = target - nums[i]

            if complement in hashmap.keys():
                return [hashmap[complement], i]  # [index, index]

            hashmap[nums[i]] = i


nums = [2, 7, 11, 15]
target = 9

s = Solution()
result = s.twoSum(nums, target)
print(result)
