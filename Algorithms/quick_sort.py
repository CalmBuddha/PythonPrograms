
# =============================================================
# Quick Sort
#
# Reference: https://youtu.be/QN9hnmAgmOc?si=oyzveDMstdrqajal
# =============================================================

# lb - lower bound
# ub - upper bound
def quick_sort(nums, lb, ub):
    # Check if sub-array has more than one element
    if lb < ub:
        # Partition the list and get the pivot index
        pivot_index = partition(nums, lb, ub)

        # Recursively sort the left sub-list
        quick_sort(nums, lb, pivot_index - 1)

        # Recursively sort the right sub-list
        quick_sort(nums, pivot_index + 1, ub)


# Logically partition the list.
def partition(nums, lb, ub):
    pivot = nums[lb]  # choose the pivot (first element)
    start = lb        # start pointer set to lb
    end = ub          # end pointer set to ub

    # Repeat until pointers cross
    while start < end:
        # Find an element greater than the pivot
        while start <= ub and nums[start] <= pivot:
            start += 1

        # Find an element smaller than the pivot
        while end >= lb and nums[end] > pivot:
            end -= 1

        # Swap element of start and end pointers
        if start < end:
            nums[start], nums[end] = nums[end], nums[start]

    # Place pivot in the correct position
    nums[lb], nums[end] = nums[end], nums[lb]

    # Return pivot's index
    return end


nums = [7, 6, 10, 5, 9, 2, 1, 15, 7]
lb = 0
ub = len(nums) - 1

quick_sort(nums, lb, ub)
print("After applying quick sort:", *nums)
