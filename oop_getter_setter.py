class Person:
    def __init__(self, name, age):
        self._name = name      # protected attribute
        self._age = age

    # Getter for name
    # @property converts the method name() into a property of the class.
    @property
    def name(self):
        return self._name

    # Setter for name
    @name.setter
    def name(self, value):   # Method name must match property name
        self._name = value

    # Getter for age
    @property
    def age(self):
        return self._age

    # Setter for age
    @age.setter
    def age(self, value):
        self._age = value


# Create object
p = Person("Alice", 25)

# Access protected attributes using getters.
print(p.name)  # Alice
print(p.age)   # 25

# Modify attributes using setters
p.name = "Bob"
p.age = 30
print(p.name)  # Bob
print(p.age)   # 30
