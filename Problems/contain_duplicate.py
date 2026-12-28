
# =========================================================
# Problem: Contains duplicate.
# Source: https://neetcode.io/problems/duplicate-integer/question?list=neetcode150
# =========================================================

# =========================================================
# Using dictionary
# Time complexity: O(n)
# =========================================================

class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        cnt_dict = {}  # count_dictionary
        for num in nums:
            cnt_dict.setdefault(num, 0)
            cnt_dict[num] += 1
        
        for occurrence in cnt_dict.values():
            if occurrence > 1:
                return True
        
        return False

s = Solution()
print(s.hasDuplicate([1,2,3,3]))

# =========================================================
# Using set.
# Time complexity: O(n)
# =========================================================

class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            else:
                seen.add(num)
        
        return False

s = Solution()
print(s.hasDuplicate([1,2,3,3]))

# =========================================================
# Using set() and len()
# Time complexity: O(n)
# =========================================================

class Solution:
    def hasDuplicate(self, nums: list[int]) -> bool:
        return len(set(nums)) < len(nums)

s = Solution()
print(s.hasDuplicate([1,2,3,3]))