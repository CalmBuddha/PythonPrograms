
# ==============================================================
# Problem statement: 
# https://leetcode.com/problems/longest-common-prefix?envType=problem-list-v2&envId=array
# Time complexity: ?
# ==============================================================

class Solution:
    def longestCommonPrefix(self, strs):
        min_len_str = min([len(s) for s in strs])
        prefix = ""

        for i in range(min_len_str):
            ch = strs[0][i]

            for word in strs[1:]:
                if word[i] != ch:
                    return prefix

            prefix += ch

        return prefix


strs = ["flower", "flow", "flight"]
s = Solution()
result = s.longestCommonPrefix(strs)
print(result)


# ==============================================================
# Solution using zip function.
# Explanation: https://drive.google.com/file/d/10YJb-hZYrHEoN1BSMIr7Yk9l5TIPlbJd/view?usp=sharing
# Time complexity: O(n)
#
# Test case: ["flower", "flow", "flight"]
# Test case: ["dog","racecar","car"]
# Test case: ["cir", "car"]
# ==============================================================

class Solution:
    def longestCommonPrefix(self, strs):
        prefix = ""

        for char in zip(*strs):
            if len(set(char)) != 1:
                break
            else:
                prefix += char[0]

        return prefix


strs = ["flower", "flow", "flight"]
strs = ["cir", "car"]

s = Solution()
result = s.longestCommonPrefix(strs)
print(result)
