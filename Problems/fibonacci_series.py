n = 10
a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c

# ===========================================================
# Fibonacci series using recursion.
# ===========================================================

""" def fibonacci(n):
    if n <= 1:
        return n
    
    return fibonacci(n - 1) + fibonacci(n - 2)

n = 10
for i in range(n):
    print(fibonacci(i), end=" ") """
