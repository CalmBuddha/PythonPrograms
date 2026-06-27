# =============================================================
# Merge Sort
#
# Learn through video:
# Reference: https://youtu.be/jlHkDBEumP0?si=WyNcnNQvfGsotJE6
#
# Merge sort dry run: 
# https://drive.google.com/file/d/1yjVNpYjksdN1O92hOUbRDLV4hrmHfhSk/view?usp=sharing
#
# Merge Sort Recursive method Diagram:
# https://drive.google.com/file/d/10xIniOwPKxnu6C4wEi4ZjKGsPF72nH2o/view?usp=sharing
# =============================================================

count = 0


def merge_sort(nums):
    if len(nums) > 1:
        mid = len(nums) // 2

        left = nums[:mid]
        right = nums[mid:]

        # Recursively sort both halves
        merge_sort(left)
        merge_sort(right)

        # Merge the two sorted halves
        i = j = k = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                nums[k] = left[i]
                i += 1
            else:
                nums[k] = right[j]
                j += 1

            k += 1

        # Copy remaining elements from left
        while i < len(left):
            nums[k] = left[i]
            i += 1
            k += 1

        # Copy remaining elements from right
        while j < len(right):
            nums[k] = right[j]
            j += 1
            k += 1

nums = [7, 8, 4, 10, 8, 3, 1, 4]
merge_sort(nums)
print(nums)
