
# =================================================================
# Problem: Two Integer Sum. Space complexity must be O(1).
# https://neetcode.io/problems/two-integer-sum-ii/question?list=neetcode150
# =================================================================

# =================================================================
# Using binary search.
# Time complexity: O(n * logn)
# =================================================================

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n = len(numbers)
        for i in range(n):
            difference = target - numbers[i]

            left = i + 1
            right = n - 1
            while left <= right:
                mid = (left + right) // 2

                if difference < numbers[mid]:
                    right = mid - 1
                elif difference > numbers[mid]:
                    left = mid + 1
                else:
                    return [i+1, mid+1]  # +1 to show array start with index 1


# =================================================================
# Using two pointer.
# Time complexity: O(n)
# =================================================================

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        n = len(numbers)
        left = 0
        right = n - 1

        while left < right:
            sum = numbers[left] + numbers[right]
            if sum > target: 
                right -= 1
            elif sum < target:
                left += 1
            else:
                return [left, right]

            

            



            


