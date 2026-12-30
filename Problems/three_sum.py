
# ================================================================
# Problem: 3Sum
# https://neetcode.io/problems/three-integer-sum/question?list=neetcode150
# ================================================================

# ================================================================
# Brute force.
# Time complexity: (n * n * n * n * n)
# ================================================================

nums = [-1,0,1,2,-1,-4]
n = len(nums)

l = []

for i in range(0, n - 2):
    for j in range(i + 1, n - 1):
        for k in range(j + 1, n):
            if nums[i] + nums[j] + nums[k] == 0:
                if not sorted([nums[i], nums[j], nums[k]]) in l:
                    l.append([nums[i], nums[j], nums[k]])


# ================================================================
# Using sorting and two pointers.
# Time complexity: (n * n)
# 
# Time complexity explaination:
# https://drive.google.com/file/d/1Bkuq215TbWryHfr4orVb68Q8WisXQNOo/view?usp=sharing
#
# Image explaination of code:
# https://drive.google.com/file/d/1TvYiZR5Ya9VONl84I1vy0fUV7G1CTioV/view?usp=sharing
# ================================================================

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()  
        n = len(nums)
        result = []

        for i in range(n-2):

            # Skip duplicate element
            if i > 0 and nums[i] == nums[i-1]:
                continue

            # Remaining elements cannot sum to zero
            if nums[i] > 0:
                break

            left = i + 1
            right = n - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total > 0:
                    right -= 1

                elif total < 0:
                    left += 1

                else:
                    result.append([nums[i], nums[left], nums[right]])

                    right -= 1
                    left += 1

                    # After right element is selected for final result
                    # Skip duplicate right element recursively
                    while left < right and nums[right] == nums[right + 1]:  
                        right -= 1

                    # After left element is selected for final result
                    # Skip duplicate left element recursively
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
        return result    

s = Solution()
print(s.threeSum([-1,0,1,2,-1,-4]))

