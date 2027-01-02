from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        win_dict = defaultdict(int)  # element occurrence dictionary
        win_len = 0                  # window length
        longest = 0                  # longest repeating character
        l = 0                        # right pointer
        r = 0                        # left pointer

        while r < len(s):

            win_len = r - l + 1
            win_dict[s[r]] += 1
            
            while (win_len - max(win_dict.values(), default=0)) > k:
                win_dict[s[l]] -= 1
                l += 1
                win_len = r - l + 1

            longest = max(longest, win_len)
            r += 1

        return longest

            
            

s = Solution()
print(s.characterReplacement("ABCDE", 2))





























