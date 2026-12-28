
# ============================================================
# Problem statement: Find duplicates in a list.
# Time complexity: O(n)
# ============================================================

nums = [5, 2, 8, 2, 1, 5, 9, 3, 8, 7, 2, 1]
cnt_dict = dict()

for num in nums:
    cnt_dict.setdefault(num, 0)
    cnt_dict[num] += 1

print(cnt_dict)

duplicates = []
for num, occurrence in cnt_dict.items():
    if occurrence > 1:
        duplicates.append(num)

print("Duplicate(s) values =>", duplicates)

# ============================================================
# Using defaultdict.
# Time complexity: O(n)
# ============================================================

from collections import defaultdict

nums = [5, 2, 8, 2, 1, 5, 9, 3, 8, 7, 2, 1]
d = defaultdict(int)

for i in range(len(nums)):
    d[nums[i]] += 1

dv = []  # store duplicate values
for k, v in d.items():
    if v > 1:
        dv.append(k)

print(dv)

# ============================================================
# Using set.
# Time complexity: O(n)
# ============================================================

nums = [5, 2, 8, 2, 1, 5, 9, 3, 8, 7, 2, 1]
seen = set()
duplicates = set()

for num in nums:
    if num in seen:
        duplicates.add(num)
    else:
        seen.add(num)

print(duplicates)
