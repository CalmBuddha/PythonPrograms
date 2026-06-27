# ---------------------------------
# GENERATOR OBJECT
# ---------------------------------
# A generator object is an iterator created by a
# generator function or a generator expression.
# It produces values one at a time, only when
# needed — this is called lazy evaluation.
#
# Refer: https://drive.google.com/file/d/1EPI4tfsH7jwmFnoY_utLd2xTbZD8FHip/view?usp=sharing
# ---------------------------------


from sys import getsizeof


print('\n1. ----------------------')


# Creating generator object using yield
def counter():
    for i in range(5):
        yield i


gen = counter()
print(gen)  # <generator object counter at 0x000002671CF96740>


print('\n1.1 ----------------------')


# Creating generator object using generator expression
gen = (x*2 for x in range(10))
print(gen)  # <generator object <genexpr> at 0x000002864CFFB440>


print('\n2. ----------------------')


# Using generator object through loop
gen = (x*2 for x in range(10))
for value in gen:
    print(value)

# Using generator object through next() function
gen = (x*2 for x in range(10))
print(next(gen))  # 0
print(next(gen))  # 2
print(next(gen))  # 4


print('\n3. ----------------------')


# Size difference between generator object and list object
values = (x*2 for x in range(1_000_000))
print("Size of gen: ", getsizeof(values))  # 200

values = [x*2 for x in range(1_000_000)]
print("Size of list: ", getsizeof(values))  # 8448728


print('\n4. ----------------------')
