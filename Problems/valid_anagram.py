
# ===============================================================
# Problem statement: Valid Anagram
# https://neetcode.io/problems/is-anagram/question?list=neetcode150
# ===============================================================

# ===============================================================
# Test case:
# s = "eat"          t = "ate"
# s = "a"            t = "at"
# s = "listen"       t = "silent"
# ===============================================================

# ===============================================================
# Using sorting.
# Time complexity: O(n*logn + m*logm)
# ===============================================================

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted_s = ''.join(sorted(s))
        sorted_t = ''.join(sorted(t))
        if sorted_s == sorted_t:
            return True
        else:
            return False

s = Solution("anagram", "nagaram")
print(s)

# ===============================================================
# Using dictionary.
# Time complexity: O(n + m)
# Time complexity: O(N) , N = n + m
#
# Time complexity explaination:
# https://drive.google.com/file/d/1IXxMf92PlKUQZv2RiDWL5QsUSloSVISS/view?usp=sharing
# ===============================================================

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        t_dict = {}

        for letter in s:
            s_dict.setdefault(letter, 0)
            s_dict[letter] += 1
        
        for letter in t:
            t_dict.setdefault(letter, 0)
            t_dict[letter] += 1

        return s_dict == t_dict

s = Solution("anagram", "nagaram")
print(s)

# ===============================================================
# Using dictionary and single loop.
# Time complexity: O(n)
# ===============================================================

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_dict = {}
        t_dict = {}
        for i in range(len(s)):
            s_dict[s[i]] = 1 + s_dict.get(s[i], 0)
            t_dict[t[i]] = 1 + t_dict.get(t[i], 0)

        return s_dict == t_dict

s = Solution("anagram", "nagaram")
print(s)