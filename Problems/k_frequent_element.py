
# ==============================================================
# Problem: Top K frequent elements
# https://neetcode.io/problems/top-k-elements-in-list/question?list=neetcode150
# ==============================================================

# ==============================================================
# Using dictionary and sorting.
# Time complexity: O(n * logn)
# ==============================================================

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        occ_dict = {}  # occurrence_dictionary
        for num in nums:
            occ_dict.setdefault(num, 0)
            occ_dict[num] += 1
        
        # sorted_occurrence
        sor_occ = sorted(occ_dict.items(),  
                            key=lambda x: x[1], reverse=True)

        return [num for num, occurrence in sor_occ[:k]]

s = Solution()
result = s.topKFrequent([1,2,2,3,3,3], 2)
print(result)