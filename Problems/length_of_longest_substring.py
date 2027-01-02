
# ==============================================================
# Problem: Longest Substring Without Repeating Characters
# https://neetcode.io/problems/longest-substring-without-duplicates/question?list=neetcode150
# ==============================================================

# ==============================================================
# Using variable-size sliding window and hash-set.
# Time complexity: O(n)
#
# Hints:
# https://drive.google.com/file/d/1NmSJTaAgLkjrEbmp-c5pJaE8f9cOHd9k/view?usp=sharing
#
# Time complexity explaination:
# https://drive.google.com/file/d/147_11kjaA5HBXEHLX9qIl4Wl7ZG62Cqg/view?usp=sharing
# ==============================================================

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        window_len = 0    # window length
        longest = 0       # length of longest substring
        left = 0
        right = 0

        while right < len(s):
            while s[right] in window:
                window.remove(s[left])
                left += 1

            window.add(s[right])
            window_len = right - left + 1
            longest = max(longest, window_len)
            right += 1

        return longest


s = Solution()
print(s.lengthOfLongestSubstring("abcbd"))
















