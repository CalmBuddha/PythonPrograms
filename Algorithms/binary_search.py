
def binary_search(nums, target):
    lb = 0               # lower bound
    ub = len(nums) - 1   # upper bound

    while lb <= ub:
        mid = (lb + ub) // 2

        if nums[mid] == target:
            return mid
        elif target < nums[mid]:
            ub = mid - 1
        else:
            lb = mid + 1

    return -1


nums = [2, 4, 7, 10, 13, 16, 19, 23, 27, 30]
target = 10

result = binary_search(nums, target)

if result == -1:
    print("Target is not found.")
else:
    print("Target found at index: ", result)
