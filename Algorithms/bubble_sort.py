# =============================================================
# Bubble Sort
#
# Reference: https://youtu.be/o4bAoo_gFBU?si=y8UDHKD08fX6vt09
# =============================================================
def bubble_sort(nums):
    n = len(nums)

    # Loop for passes
    for i in range(n - 1):
        # Track if any swaps are made.
        swapped = False              

        # Compare adjacent elements, 
        # if elements are in the wrong order, 
        # swap them.
        for j in range(n - 1 - i):   
            if nums[j] > nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
                swapped = True  # Mark that a swap occurred.

        # If no swap occur in a pass, list is sorted.
        if swapped == False:
            break


nums = [66, 33, 40, 22, 55, 88, 11, 33, 80, 20, 50, 44, 77, 30]
bubble_sort(nums)
print("After applying bubble sort:", *nums)
