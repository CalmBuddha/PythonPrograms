# ===============================================================
# Problem: Given an array of integers nums and an integer k,
# find the maximum sum of any contiguous subarray of size k.
#
# Sliding window technique:
# https://drive.google.com/file/d/18zlRcEOEDNs1dyfI0KFiFTxUrmY6pwDP/view?usp=sharing
# ===============================================================

nums = [2, 1, 5, 1, 3, 2]
k = 3  # window_size
n = len(nums)

window_sum = 0

for i in range(k):
    window_sum += nums[i]

max_sum = window_sum

for i in range(k, n):
    window_sum = window_sum - nums[i - k] + nums[i]
    max_sum = max(max_sum, window_sum)

print(max_sum)

