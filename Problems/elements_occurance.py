# ============================================================
# Problem statement: Find elements with most occurrence
# Time complexity: O(n)
#
# Time complexity explaination:
# https://drive.google.com/file/d/1lpyPjS2vrSKhS1UQZApF3107UlZJj7H0/view?usp=sharing
# ============================================================

""" 
elements = [20, 30, 10, 20, 10, 20, 10, 50, 25, 50]
cnt_dict = dict()  # count_dictionary

for e in elements:
    cnt_dict.setdefault(e, 0) 
    cnt_dict[e] += 1

print(cnt_dict)  # {20: 3, 30: 1, 10: 3, 50: 1, 25: 1}

# sorted_count
srt_cnt = sorted(cnt_dict.items(), key=lambda x: x[1], reverse=True)  
print(srt_cnt)  
# [(20, 3), (10, 3), (30, 1), (50, 1), (25, 1)]

max_occurrence = srt_cnt[0][1]  # 3
result = []
for element, occurrence in srt_cnt:
    if occurrence == max_occurrence:
        result.append((element, occurrence))
    else:
        break

for element, occurrence in result:
    print("Element with most occurrence =>", element)
    print("Number of times =>", occurrence, "\n")
 """
# ============================================================
# Efficient version
# ============================================================
elements = [20, 30, 10, 50, 20, 10, 20, 10, 50, 25, 50, 70, 80]
cnt_dict = dict()  # count_dictionary

for e in elements:
    cnt_dict.setdefault(e, 0) 
    cnt_dict[e] += 1

print(cnt_dict)  # {20: 3, 30: 1, 10: 3, 50: 3, 25: 1, 70: 1, 80: 1}

max_occurrence = max(cnt_dict.values(), default=0)  # 3
result = []
for element, occurrence in cnt_dict.items():
    if occurrence == max_occurrence:
        result.append(element)

print("Element(s) =>", result)
print("Occurrence =>", max_occurrence)

# ============================================================
# Inefficient version
# Time complexity (worst): O(n * n)
#
# Time complexity explaination:
# https://drive.google.com/file/d/1Cn2fK-W3C6qqG--Vu6TTAVqFzR9U_NeQ/view?usp=sharing
# ============================================================

elements = [20, 30, 10, 50, 20, 10, 20, 10, 50, 25, 50, 70, 80]

seen = []
elem_occur = []  # element_occurrence
for element in elements:
    if element in seen:
        continue
    else:
        seen.append(element)
        occurrence = elements.count(element)
        elem_occur.append((element, occurrence))

max_occurrence = 0
for element, occurrence in elem_occur:
    if occurrence > max_occurrence:
        max_occurrence = occurrence

result = []
for element, occurrence in elem_occur:
    if occurrence == max_occurrence:
        result.append(element)

print("Element(s) =>", result)
print("Occurrence=>", max_occurrence)