# =========================================================
# Problem statement:
# https://leetcode.com/problems/group-anagrams/description/
# https://neetcode.io/problems/anagram-groups/question?list=neetcode150
# =========================================================

# =========================================================
# Using dictionary.
# Time complexity: O(n * k log k)
#
# Time complexity explaination:
# https://drive.google.com/file/d/12CVLwxZVyErYRKBylWuY9f02TCffpuWl/view?usp=sharing
# =========================================================

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

grp_anags = {}  # grouped_anagrams
for word in strs:
    sort_word = ''.join(sorted(word))  # sorted_word
    grp_anags.setdefault(sort_word, [])
    grp_anags[sort_word].append(word)

for grp_anag in grp_anags.values():
    print(grp_anag)

# =========================================================
# Using dictionary and without sorting.
# Time complexity: O(n * m)
# =========================================================

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        grp_ang = {}
        for word in strs:
            word_rep = [0] * 26  # word_representation
            for c in word:  # character
                word_rep[ord(c) - ord('a')] += 1
            
            word_rep = tuple(word_rep)
            grp_ang.setdefault(word_rep, [])
            grp_ang[word_rep].append(word) 

        return list(grp_ang.values()) 

strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
s = Solution()
result = s.groupAnagrams(strs)
print(result)

# =========================================================
# Solution from youtube video:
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




