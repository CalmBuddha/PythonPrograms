# ==============================================================
# Problem statement: Container With Most Water
# https://neetcode.io/problems/max-water-container/question?list=neetcode150
# ==============================================================

# ==============================================================
# Test case:
# heights = [1,7,2,5,4,7,3,6]
# heights = [2,2,2]
# heights = [1,7,2,5,12,3,500,500,7,8,4,7,3,6]
# ==============================================================

# ==============================================================
# Using two pointer.
# Time complexity: O(n)
# ==============================================================

class Solution:
    def maxArea(self, heights: list[int]) -> int:
        area = 0
        left = 0                 
        right = len(heights) - 1  
        width = 0                 
        height = 0             

        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            area = max(area, width * height)

            # Find biggest container by comparing
            # height of left and right side
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
            
        return area

s = Solution()
result = s.maxArea([1,7,2,5,12,3,500,500,7,8,4,7,3,6])
print(result)