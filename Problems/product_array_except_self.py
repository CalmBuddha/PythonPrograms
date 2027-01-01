# =====================================================================
# Problem: Products of Array Except Self
# https://neetcode.io/problems/products-of-array-discluding-self/question?list=neetcode150
# =====================================================================

# =====================================================================
# Using division.
# Time complexity: O(n)
# =====================================================================

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        product = 1
        zero_count = 0

        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                product *= num
        
        if zero_count > 1: return [0] * len(nums)

        res = [0] * len(nums)
        for i, n in enumerate(nums):
            if zero_count > 0:
                if n != 0:
                    res[i] = 0
                else:
                    res[i] = product
            else:
                res[i] = product // n

        return res

# =====================================================================
# Using division (compact version).
# Time complexity: O(n)
# =====================================================================

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prod, zero_cnt = 1, 0
        for num in nums:
            if num:
                prod *= num
            else:
                zero_cnt +=  1
        if zero_cnt > 1: return [0] * len(nums)

        res = [0] * len(nums)
        for i, c in enumerate(nums):
            if zero_cnt: res[i] = 0 if c else prod
            else: res[i] = prod // c
        return res

# =====================================================================
# Using prefix and suffix array.
# Time complexity: O(n)
# =====================================================================

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [0] * n
        pref = [0] * n
        suff = [0] * n

        pref[0] = suff[n - 1] = 1
        for i in range(1, n):
            pref[i] = nums[i - 1] * pref[i - 1]
        for i in range(n - 2, -1, -1):
            suff[i] = nums[i + 1] * suff[i + 1]
        for i in range(n):
            res[i] = pref[i] * suff[i]
        return res


