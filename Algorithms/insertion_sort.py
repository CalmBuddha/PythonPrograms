
# =============================================================
# Insertion Sort
#
# Reference: https://youtu.be/eTvQIbB-AuE?si=ryn8qWShPpO7bnkY
# Reference: https://youtu.be/yCxV0kBpA6M?si=x2yoH9YZqfedifTx
# =============================================================

def insertion_sort(nums):
    n = len(nums)

    # Initially sorted portion of list has one element.
    # Iterate over the entire unsorted list.
    for i in range(1, n):
        # Element to be inserted into the sorted portion of list.
        temp = nums[i]

        # Compare the element with sorted portion of the
        # list to find it's correct position in the sorted list.
        # In sorted list, shift elements that are larger than element.
        j = i - 1

        while j >= 0 and nums[j] > temp:
            nums[j+1] = nums[j]
            j -= 1

        # Place element in its correct position
        # in the sorted portion of list.
        nums[j+1] = temp


nums = [7, 8, 4, 10, 8, 3, 1, 4]
insertion_sort(nums)
print(nums)
