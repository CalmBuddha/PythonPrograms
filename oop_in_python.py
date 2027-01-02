# ===================================================
# OBJECT ORIENTED PROGRAMMING IN PYTHON
# ===================================================

# Class names should be written in CamelCase.

# Creating an object from a class is called instantiation
# The object you create is called an instance.

# Variables accessed through an instance are called attributes
# Functions defined inside a class are called methods.

# The __init__() method is a special method that Python runs
# automatically whenever a new instance is created.
# Always use two underscores on each side of __init__()
# Using only one underscore prevents Python from calling it automatically.

# "self" is a reference to the current instance (object) of a class. 
# It allows you to access the attributes and methods belonging
# to that particular object.

# The "self" parameter must be the first parameter of every instance method.
# Python passes the current instance as the value of self when calling a method.
# self gives the current instance access to its attributes and methods.

# Any variable prefixed with "self" becomes an instance attribute.
# Instance attributes are available to all methods in the class
# They can also be accessed through any instance created from the class.

# Magic methods: https://rszalski.github.io/magicmethods/


print('\n1. ----------------------')


class Point:
    # Class attribute
    default_color = "red"

    # Class method
    # Automatically pass the class "Point" as "cls" argument
    @classmethod
    def zero(cls):
        return cls(0, 0)

    # Magic method
    # Self is a reference to the current object of the class
    def __init__(self, x, y):
        # Instance attributes
        self.x = x
        self.y = y

    # Magic method
    def __str__(self):
        return f"({self.x}, {self.y})"

    # Instance methods
    def draw(self):
        print(f"Point ({self.x}, {self.y})")


point = Point(1, 2)
print(type(point))               # <class '__main__.Point'>
print(isinstance(point, Point))  # True
print(isinstance(point, int))    # False

print(point.x)  # 1
print(point.y)  # 2
point.draw()    # Point (1, 2)

# Accessing class attribute
print(Point.default_color)  # red
print(point.default_color)  # red

# Accessing class method
zero_point = Point.zero()
zero_point.draw()  # Point (0, 0)

print(point)  # (1, 2)


print('\n1. ----------------------')


# Comparing objects
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Magic method
    def __eq__(self, other):
        return (self.x == other.x) and (self.y == other.y)

    def __gt__(self, other):
        return (self.x > other.x) and (self.y > other.y)


point = Point(1, 2)
other = Point(1, 2)
print(point == other)  # True

point = Point(10, 20)
other = Point(1, 2)
print(point > other)   # True
print(point < other)   # False


print('\n1. ----------------------')


# Arithmetic operation on objects
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Magic method
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)


point = Point(1, 2)
other = Point(1, 2)
combined = point + other
print(combined.x)  # 2
print(combined.y)  # 4


print('\n1. ----------------------')


# Custom container
class TagCloud:
    def __init__(self):
        self.__tags = {}

    def add(self, tag):
        tag = tag.lower()
        self.__tags[tag] = self.__tags.get(tag, 0) + 1

    def __getitem__(self, tag):
        tag = tag.lower()
        return self.__tags.get(tag, 0)

    def __setitem__(self, tag, count):
        tag = tag.lower()
        self.__tags[tag] = count

    def __len__(self):
        return len(self.__tags)

    def __iter__(self):
        return iter(self.__tags)


cloud = TagCloud()
cloud.add('Python')
cloud.add('python')
cloud.add('python')

cloud['python'] = 10
print(cloud['python'])  # 10
print(len(cloud))       # 1

for tag in cloud:
    print(tag)  # python


print('\n1. ----------------------')


class Dog:
    """A simple attempt to model a dog."""    # docstring

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sit(self):
        """Simulate a dog sitting in response to a command."""
        print(f"{self.name} is now sitting.")

    def roll_over(self):
        """Simulate rolling over in response to a command."""
        print(f"{self.name} rolled over!")


# Making an instance from a class
my_dog = Dog('Harry', 10)

# To access the attributes of an
# instance, we use dot notation.
print(f"My dog's name is {my_dog.name}.")
print(f"My dog is {my_dog.age} years old.")

# We use dot notation to call any method
# defined in the class.
my_dog.sit()
my_dog.roll_over()

print()

# Creating multiple instances.
your_dog = Dog('Lucy', 3)
print(f"Your dog's name is {your_dog.name}.")
print(f"Your dog is {your_dog.age} years old.")
your_dog.sit()
your_dog.roll_over()


print('\n2. ----------------------')


# Setting a default value for an attribute.
class Car:
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")


my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())
my_new_car.read_odometer()


print('\n3. ----------------------')


# Modifying an attribute's value directly.
class Car:
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")


my_new_car.odometer_reading = 23  # modifying attribute's value
my_new_car.read_odometer()


print('\n4. ----------------------')


# Modifying an attribute's value through a method.
class Car:
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """
        Set the odometer reading to the given value.
        Reject the change if it attempts to roll the odometer back.
        """
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())

my_new_car.update_odometer(100)
my_new_car.read_odometer()

my_new_car.increment_odometer(100)
my_new_car.read_odometer()


print('\n5. ----------------------')


# Inheritance

# When you’re writing a new class based on
# an existing class, you’ll often want to
# call the __init__() method from the
# parent class. This will initialize any
# attributes that were defined in the
# parent __init__() method and make them
# available in the child class.

# The super() function is a special function
# that allows you to call a parent's method
# from the child class.

class Car:
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """
        Set the odometer reading to the given value.
        Reject the change if it attempts to roll the odometer back.
        """
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """Initialize attributes of the parent class."""
        super().__init__(make, model, year)


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())


print('\n6. ----------------------')


# Defining attributes and methods for the child class.
class Car:
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """
        Set the odometer reading to the given value.
        Reject the change if it attempts to roll the odometer back.
        """
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an electric car.
        """
        super().__init__(make, model, year)
        self.battery_size = 40

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.battery_size}-kWh battery.")


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.describe_battery()


print('\n7. ----------------------')


# Overriding methods from the parent class.

# You can override any method from the
# parent class that does not fit what
# you are trying to model with the
# child class.

class Car:
    def __init__(self):
        pass

    def fill_gas_tank(self):
        print("Filling car's gas tank...")


class ElectricCar(Car):

    def __init__(self):
        pass

    def fill_gas_tank(self):
        """Electric cars don't have gas tanks."""
        print("This car doesn't have a gas tank!")


my_car = Car()
my_car.fill_gas_tank()

my_ec = ElectricCar()
my_ec.fill_gas_tank()


print('\n8. ----------------------')


# Instances as attributes.
# You can break your large class into smaller
# classes that work together; this approach
# is called composition.
class Car:
    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """
        Set the odometer reading to the given value.
        Reject the change if it attempts to roll the odometer back.
        """
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


class Battery:
    """A simple attempt to model a battery for an electric car."""

    def __init__(self, battery_size=65):
        """Initialize the battery's attributes."""
        self.battery_size = battery_size

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.battery_size}-kWh battery.")

    def get_range(self):
        """Print a statement about the range this battery provides."""
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225
        print(f"This car can go about {range} miles on a full charge.")


class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an electric car.
        """
        super().__init__(make, model, year)
        self.battery = Battery()


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()


print('\n9. ----------------------')


class User:
    """Represent a simple user profile."""

    def __init__(self, first_name, last_name, username, email, location):
        """Initialize the user."""
        self.first_name = first_name.title()
        self.last_name = last_name.title()
        self.username = username
        self.email = email
        self.location = location.title()
        self.login_attempts = 0

    def describe_user(self):
        """Display a summary of the user's information."""
        print(f"\n{self.first_name} {self.last_name}")
        print(f"  Username: {self.username}")
        print(f"  Email: {self.email}")
        print(f"  Location: {self.location}")

    def greet_user(self):
        """Display a personalized greeting to the user."""
        print(f"\nWelcome back, {self.username}!")

    def increment_login_attempts(self):
        """Increment the value of login_attempts."""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Reset login_attempts to 0."""
        self.login_attempts = 0


class Admin(User):
    """A user with administrative privileges."""

    def __init__(self, first_name, last_name, username, email, location):
        """Initialize the admin."""
        super().__init__(first_name, last_name, username, email, location)

        # Initialize an empty set of privileges.
        self.privileges = Privileges()


class Privileges:
    """A class to store an admin's privileges."""

    def __init__(self, privileges=[]):
        self.privileges = privileges

    def show_privileges(self):
        print("\nPrivileges:")
        if self.privileges:
            for privilege in self.privileges:
                print(f"- {privilege}")
        else:
            print("- This user has no privileges.")


eric = Admin('eric', 'matthes', 'e_matthes', 'e_matthes@example.com', 'alaska')
eric.describe_user()

eric.privileges.show_privileges()

print("\nAdding privileges...")
eric_privileges = [
    'can reset passwords',
    'can moderate discussions',
    'can suspend accounts',
]
eric.privileges.privileges = eric_privileges
eric.privileges.show_privileges()


print('\n10. ----------------------')


# Private members
class Product:
    def __init__(self, name, price):
        # Private members
        self.__name = name
        self.__price = price


product = Product("Moisturizer", 400)

# Display all attributes of the object in dictionary form
print(product.__dict__)
# {'_Product__name': 'Moisturizer', '_Product__price': 374}

# Accessing private members
# print(product.__name)         # Error
print(product._Product__name)   # Moisturizer
print(product._Product__price)  # 400


print('\n11. ----------------------')


# =============================
# PROPERTY METHOD
# =============================
# - Syntax: property(fget=None, fset=None, fdel=None, doc=None)
#
# - Refer: 
# - https://drive.google.com/file/d/1ry6BJeJNN50NLPX-XbkuJYjFibOwTwhw/view?usp=sharing
# =============================

class Product:
    def __init__(self, price):
        self.set_price(price)

    def get_price(self):
        return self.__price

    def set_price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self.__price = value

    price = property(get_price, set_price)


# product = Product(-10)  # Error
product = Product(10)
print(product.price)      # calls get_price()
product.price = 20        # calls set_price()
print(product.price)


print('\n12. ----------------------')


# Decorators
# Refer: https://drive.google.com/file/d/1UsBaYHezoW8t74VN2OOj77fO6m1Xo2nX/view?usp=sharing
class Product:
    def __init__(self, price):
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self.__price = value


# product = Product(-10)  # Error
product = Product(10)
print(product.price)      # 10
product.price = 20
print(product.price)      # 20


print('\n13. ----------------------')
