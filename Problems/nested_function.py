
# A closure allows a function to access and remember variables
# from its enclosing scope even after the enclosing function
# has finished execution.

# nonlocal keyword can only be used inside nested function.

# Code explaination:
# https://drive.google.com/file/d/1bn_1dQMCzWCdnX_x2K7H5Nmu4w46euNm/view?usp=sharing

def outer():
    x = 10

    def inner():
        nonlocal x  # closure
        x += 5
        return x

    return inner  # return the function reference without executing it

a = outer()
b = outer()

print(a())  # 15
print(a())  # 20
print(b())  # 15
print(a())  # 25
print(b())  # 20