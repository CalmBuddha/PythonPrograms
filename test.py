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

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                if total > nums[i]:
                    right -= 1
                    # skip duplicate right element
                    if nums[right] == nums[right + 1]:  
                        right -= 1
                else:
                    left += 1
                    # skip duplicate left element
                    if nums[left] == nums[left - 1]:
                        left += 1

        return result    

s = Solution()
print(s.threeSum([-1,0,1,2,-1,-4]))



            



