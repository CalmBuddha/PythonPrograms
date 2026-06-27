
def linear_search(numbers, target):
    numbers_len = len(numbers) - 1

    for i in range(numbers_len):
        if numbers[i] == target:
            return i

    return -1


numbers = [15, 42, 8, 67, 23, 91, 34, 56, 12, 78]
target = 10

result = linear_search(numbers, target)

if result == -1:
    print("Target is not found.")
else:
    print("Target found at index: ", result)
