# =========================================================
# Problem statement:
# https://leetcode.com/problems/group-anagrams/description/
#
# Learn solution from video:
# https://youtu.be/RcZsTI5h0kg?si=E7GZKqNgFjzIX7GT
# =========================================================

from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d = defaultdict(list)
        result = []

        for s in strs:
            sorted_s = tuple(sorted(s))
            d[sorted_s].append(s)

        for v in d.values():
            result.append(v)

        return result


strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
s = Solution()
result = s.groupAnagrams(strs)
print(result)
