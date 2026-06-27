# ------------------------------
# POLYMORPHISM
# ------------------------------
# Polymorphism means “many forms”
# It allows the same function or operator to behave differently
# depending on the object or context
# ------------------------------


print('\n1. ----------------------')


class TextBox:
    def draw(self):
        print("Textbox")


class DropDownList:
    def draw(self):
        print("DropDownList")


def draw(controls):
    for control in controls:
        control.draw()


tb = TextBox()
ddl = DropDownList()
draw([tb, ddl])  # polymorphism


print('\n2. ----------------------')


# A compile-time polymorphism also known as static
# polymorphism. It gets resolved during the
# compilation time of the program. Example -
# method overloading and operator overloading.

class Math:
    def add(self, a, b=0):
        return a + b


m = Math()
print(m.add(5))
print(m.add(5, 10))


print('\n3. ----------------------')


# A run-time Polymorphism is also known as
# dynamic polymorphism. It gets resolved
# during program execution (runtime). One common
# example of Run-time polymorphism
# is “method overriding”.

class Animal:
    def speak(self):
        print("Animal makes a sound")


class Dog(Animal):
    # overriding the parent method
    def speak(self):
        print("Dog barks: Woof! Woof!")


a = Animal()
d = Dog()

a.speak()
d.speak()
