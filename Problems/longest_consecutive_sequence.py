# ==============================================================
# Problem: Longest Consecutive Sequence
# https://neetcode.io/problems/longest-consecutive-sequence/question?list=neetcode150
# ==============================================================

# ==============================================================
# Using brute force.
# Time complexity: O(n * n)
# ==============================================================

# nums = [2,20,4,10,3,4,5]

# d = {}

# for i, n in enumerate(nums):
#     d[n] =  i

# i = 0
# longest = 0

# while i < len(nums):
#     j = i
#     length = 1

#     while (nums[j] + length) in d.keys():
#         length += 1
    
#     longest = max(longest, length)
#     i += 1

# print(longest)

# ==============================================================
# Using hash set.
# Time complexity: O(n)
# ==============================================================

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums = set(nums)
        longest = 0
        
        for num in nums:
            if (num - 1) not in nums:
                length = 1
                while (num + length) in nums:
                    length += 1

                longest = max(longest, length)
        
        return longest

s = Solution()
result = s.longestConsecutive([2,20,4,10,3,4,5])
print(result)


















