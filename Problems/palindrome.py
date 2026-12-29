
# ==============================================================
# Problem: Valid Palindrome
# https://neetcode.io/problems/is-palindrome/question?list=neetcode150
# ==============================================================

# ==============================================================
# Using pointer.
# Time complexity: O(n)
#
# Time complexity explaination:
# https://drive.google.com/file/d/1xe9MqMledpcieEFBhsrWTuJl53tATYZp/view?usp=sharing
# ==============================================================

class Solution:
    def isPalindrome(self, s: str) -> bool:
        cs = []  # cleaned_string
        for c in s:
            if c.isalnum():
                cs.append(c.lower())

        i = 0
        j = len(cs) - 1

        while i < j:
            if cs[i] == cs[j]:
                i += 1
                j -= 1
            else:
                return False
        
        return True

s = Solution()
result = s.isPalindrome("Was it a car or a cat I saw?")
print(result)


# ==============================================================
# Using reversed string
# Time complexity: O(n)
# ==============================================================

class Solution:
    def isPalindrome(self, s: str) -> bool:
        cs = []  # cleaned_string
        for c in s:
            if c.isalnum():
                cs.append(c.lower())

        return cs == cs[::-1]

s = Solution()
result = s.isPalindrome("Was it a car or a cat I saw?")
print(result)