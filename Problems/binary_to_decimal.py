
# ======================================================
# Problem statement: Binary to Decimal
# Time complexity: O(n)
# ======================================================

def binary_to_decimal(binary):
    rev_b = binary[::-1]  # reverse binary
    decimal = 0

    for i in range(len(rev_b)):
        if rev_b[i] == "1":
            decimal += 2**i

    return decimal


result = binary_to_decimal("110")
print(result)

# ======================================================


""" def binary_to_decimal(binary):
    decimal = 0

    for i, bit in enumerate(reversed(binary)):
        if bit == "1":
            decimal += 2**i

    return decimal


result = binary_to_decimal("110")
print(result) """
