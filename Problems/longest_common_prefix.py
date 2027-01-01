
# ==============================================================
# Problem statement: 
# https://leetcode.com/problems/longest-common-prefix?envType=problem-list-v2&envId=array
# ==============================================================

# ==============================================================
# Test case: ["flower", "flow", "flight"]
# Test case: ["dog","racecar","car"]
# Test case: ["cir", "car"]
# ==============================================================

# ==============================================================
# Time complexity: O(n * m)
# ==============================================================

class Solution:
    def longestCommonPrefix(self, strs):
        min_len_str = min([len(s) for s in strs])
        prefix = []

        for i in range(min_len_str):
            ch = strs[0][i]

            for s in strs[1:]:
                if s[i] != ch:
                    return ''.join(prefix)

            prefix.append(ch)

        return ''.join(prefix)


strs = ["flower", "flow", "flight"]
s = Solution()
result = s.longestCommonPrefix(strs)
print(result)


# ==============================================================
# Using zip function.
# Time complexity: O(n * m)
#
# Explanation: https://drive.google.com/file/d/10YJb-hZYrHEoN1BSMIr7Yk9l5TIPlbJd/view?usp=sharing
# ==============================================================

class Solution:
    def longestCommonPrefix(self, strs):
        prefix = []

        for char in zip(*strs):
            if len(set(char)) != 1:
                break
            else:
                prefix.append(char[0])

        return "".join(prefix)


strs = ["flower", "flow", "flight"]

s = Solution()
result = s.longestCommonPrefix(strs)
print(result)
