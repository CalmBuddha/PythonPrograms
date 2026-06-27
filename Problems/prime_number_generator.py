
# =============================================================
# Problem statement: Generate sequence of prime numbers.
# Refer: https://drive.google.com/file/d/1woO41E8bpAK-UTGm7KTGlmVjlrmm6zqu/view?usp=sharing
# =============================================================


from math import sqrt

n = int(input("Enter how many prime number you want: "))
count = 0
num = 2

while count < n:
    is_prime = True

    for i in range(2, int(sqrt(num)) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(num, end=" ")
        count += 1

    num += 1
