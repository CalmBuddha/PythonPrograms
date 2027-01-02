# ==============================================================
# Problem: Longest Repeating Character Replacement
# https://neetcode.io/problems/longest-repeating-substring-with-replacement/question?list=neetcode150
# ==============================================================

# ==============================================================
# Using variable-size sliding window and hash-map (dictionary).
# Time complexity: O(n + u)
#
# Hints:
# https://drive.google.com/file/d/1N1GTJdPiDPr1_3NILGv37Jvi9UJ7tHZt/view?usp=sharing
#
# Time complexity explaination:
# https://drive.google.com/file/d/1tDg-Si1xo3CQQudvYI3GepnvST0H6yla/view?usp=sharing
# ==============================================================

from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        win_dict = defaultdict(int)  # element occurrence dictionary
        win_len = 0                  # window length
        longest = 0                  # longest repeating character
        l = 0                        # left pointer
        r = 0                        # right pointer
        fre_chr = 0                  # frequently occuring character

        while r < len(s):

            win_len = r - l + 1
            win_dict[s[r]] += 1
            
            while (win_len - max(win_dict.values())) > k:
                win_dict[s[l]] -= 1
                l += 1
                win_len = r - l + 1

            longest = max(longest, win_len)
            r += 1

        return longest

s = Solution()
print(s.characterReplacement("ABCDE", 2))