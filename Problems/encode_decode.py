
# ===========================================================
# Problem: Encode and Decode Strings
# https://neetcode.io/problems/string-encode-and-decode/question?list=neetcode150
# ===========================================================

# ===========================================================
# Using two pointers.
# Time complexity: O(n + m)
#
# Time complexity explaination:
# https://drive.google.com/file/d/1mqIzWDnEViLQBh96YJArs3PPbaO1P_dO/view?usp=sharing
# ===========================================================

class Solution:
    def encode(self, strs: list[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append("#")
            res.append(s)

        return ''.join(res)

    def decode(self, s: str) -> list[str]:
        i = 0
        res = []

        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j
        
        return res


test_cases = [
    ["Hello", "World"],
    [],
    [""],
    ["", "a", ""],
    ["#", "##"],
    ["a#b", "c"],
    ["3#abc", "42"],
    ["abcdefghij", "x"],
    ["hi", "hi"],
    [" ", "\n", "\t"],
    ["😊", "你好"],
    ["a" * 1000]
]

s = Solution()
e = s.encode(test_cases[1])
d = s.decode(e)
print(e)
print(d)