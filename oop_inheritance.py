# super() is a built-in function used in inheritance
# It allows a child class to call methods of its parent class
# without explicitly referring to the parent class name

# Every Python class implicitly inherits from object class.


print('\n1. ----------------------')


# Single-level inheritance
class Person():
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        print(f"Name: {self.name}, Age: {self.age}")


class Student(Person):
    def __init__(self, name, age, student_id):
        # Calls parent __init__ method
        super().__init__(name, age)
        self.student_id = student_id

    def show_student(self):
        print(f"Student ID: {self.student_id}")


s = Student('Jennifer', 25, '5121B')
s.show_student()
s.show_info()

print(isinstance(s, Student))  # True
print(isinstance(s, Person))   # True
print(isinstance(s, object))   # True

print(issubclass(Student, Person))  # True
print(issubclass(Student, object))  # True


print('\n2. ----------------------')


# Multilevel inheritance
class Animal:
    def __init__(self, species):
        self.species = species

    def show_species(self):
        print(f"Species: {self.species}")


class Mammal(Animal):
    def __init__(self, species, habitat):
        super().__init__(species)
        self.habitat = habitat

    def show_habitat(self):
        print(f"Habitat: {self.habitat}")


class Dog(Mammal):
    def __init__(self, species, habitat, name):
        super().__init__(species, habitat)
        self.name = name

    def show_name(self):
        print(f"Name: {self.name}")


d = Dog("Canine", "Domestic", "Buddy")

d.show_species()
d.show_habitat()
d.show_name()


print('\n3. ----------------------')


# Hierarchical inheritance
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def show_brand(self):
        print(f"Brand: {self.brand}")


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model

    def show_model(self):
        print(f"Model: {self.model}")


class Bike(Vehicle):
    def __init__(self, brand, type_):
        super().__init__(brand)
        self.type_ = type_

    def show_type(self):
        print(f"Type: {self.type_}")


c = Car("Toyota", "Corolla")
b = Bike("Yamaha", "Sports")

c.show_brand()
c.show_model()

b.show_brand()
b.show_type()


print('\n3.1 ----------------------')


class InvalidOperationError(Exception):
    pass


class Stream:
    def __init__(self):
        self.opened = False

    def open(self):
        if self.opened:
            raise InvalidOperationError("Stream is already opened")
        self.opened = True

    def close(self):
        if not self.opened:
            raise InvalidOperationError("Stream is already closed")
        self.opened = False


class FileStream(Stream):
    def read(self):
        print("Reading data from file")


class NetworkStream(Stream):
    def read(self):
        print("Reading data from network")


print('\n4. ----------------------')


# Multiple inheritance
class Flyer:
    def fly(self):
        pass


class Swimmer:
    def swim(self):
        pass


class FlyingFish(Flyer, Swimmer):
    pass


print('\n4.1 ----------------------')


class Father:
    def __init__(self, father_name, father_skill):
        self.father_name = father_name
        self.father_skill = father_skill


class Mother:
    def __init__(self, mother_name, mother_skill):
        self.mother_name = mother_name
        self.mother_skill = mother_skill


class Child(Father, Mother):
    def __init__(self, father_name, father_skill, mother_name, mother_skill, child_name):
        Father.__init__(self, father_name, father_skill)
        Mother.__init__(self, mother_name, mother_skill)
        self.child_name = child_name

    def show_skills(self):
        print(f"Father: {self.father_name}, Skill: {self.father_skill}")
        print(f"Mother: {self.mother_name}, Skill: {self.mother_skill}")
        print(
            f"Child: {self.child_name}, Skills: {self.father_skill} & {self.mother_skill}")


c = Child("John", "Programming", "Mary", "Painting", "Alice")
c.show_skills()


print('\n4.2 ----------------------')


# Problem of multiple inheritance
class Employee:
    def greet(self):
        print("Employee greet")


class Person:
    def greet(self):
        print("Person greet")


class Manager(Employee, Person):
    pass


m = Manager()
m.greet()  # Employee greet


print('\n5. ----------------------')


# Method overriding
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


print('\n6. ----------------------')


# Extending built-in types
class Text(str):
    def duplicate(self):
        return self + self


class TrackableList(list):
    def append(self, object):
        print("Append called")
        super().append(object)


text = Text("Python")
print(text.duplicate())  # PythonPython

list = TrackableList()
list.append("1")         # Append called


print('\n7. ----------------------')
