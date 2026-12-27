
# Problem: Find elements with most occurance
""" 
# v1
elements = [20, 30, 10, 20, 10, 20, 10, 50, 25, 50]
cnt_dict = dict()

for e in elements:
    cnt_dict.setdefault(e, 0) 
    cnt_dict[e] += 1

print(cnt_dict)  # {20: 3, 30: 1, 10: 3, 50: 1, 25: 1}

srt_cnt = sorted(cnt_dict.items(), key=lambda x: x[1], reverse=True)
print(srt_cnt)  
# [(20, 3), (10, 3), (30, 1), (50, 1), (25, 1)]

max_occurance = srt_cnt[0][1]  # 3
result = []
for element, occurance in srt_cnt:
    if occurance == max_occurance:
        result.append((element, occurance))
    else:
        break

for element, occurance in result:
    print("Element with most occurance =>", element)
    print("Number of times =>", occurance, "\n")
 """
# ============================================================

#v2
elements = [20, 30, 10, 50, 20, 10, 20, 10, 50, 25, 50, 70, 80]
cnt_dict = dict()

for e in elements:
    cnt_dict.setdefault(e, 0) 
    cnt_dict[e] += 1

print(cnt_dict)  # {20: 3, 30: 1, 10: 3, 50: 1, 25: 1}

max_occurance = max(cnt_dict.values(), default=0)  # 3
elements = []
for element, occurance in cnt_dict.items():
    if occurance == max_occurance:
        elements.append(element)

print("Element(s) =>", *elements)
print("Occurance =>", max_occurance)