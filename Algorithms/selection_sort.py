
# =============================================================
# Selection Sort
#
# Reference: https://youtu.be/fgYlVyrt1vE?si=RezlemYF6PTMP5Ie
# Reference: https://youtu.be/9oWd4VJOwr0?si=gwNHx-A4k71neVLI
# =============================================================

def selection_sort(nums):
    n = len(nums)

    # Iterate over the entire list.
    for i in range(n):
        # Assuming value of minIndex is the smallest.
        minIndex = i

        # Iterate over the unsorted portion of list.
        for j in range(i+1, n):
            # If a smaller element is found update the minIndex.
            if nums[j] < nums[minIndex]:
                minIndex = j

        # If minIndex is updated.
        if minIndex != i:
            nums[i], nums[minIndex] = nums[minIndex], nums[i]


nums = [7, 8, 4, 10, 8, 3, 1, 4]
selection_sort(nums)
print(nums)
