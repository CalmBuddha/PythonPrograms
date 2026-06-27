
# ============================================================
# Problem statement: Find duplicates in a list.
# Time complexity: O(n)
# ============================================================

from collections import defaultdict

nums = [5, 2, 8, 2, 1, 5, 9, 3, 8, 7, 1]
d = defaultdict(int)

for i in range(len(nums)):
    d[nums[i]] += 1

dv = []  # store duplicate values
for k, v in d.items():
    if v > 1:
        dv.append(k)

print(dv)

# ============================================================
# Using set for solution.
# Time complexity: O(n)
# ============================================================

nums = [5, 2, 8, 2, 1, 5, 9, 3, 8, 7, 1]
seen = set()
duplicates = set()

for num in nums:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

print(duplicates)
