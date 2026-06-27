# Importing classes from a module.
from car_module import Car
from car_module import ElectricCar

# Importing multiple class from module.
from car_module import Car, ElectricCar

# Importing an entire module.
import car_module

# Importing all classes from a module.
# This method might create naming conflicts.
from car_module import *

# Importing a module into a module.
import sample_module

# Using aliases
from car_module import ElectricCar as EC

print('\n1. ----------------------')

my_new_car = Car('audi', 'a4', 2024)
print(my_new_car.get_descriptive_name())
my_new_car.odometer_reading = 23
my_new_car.read_odometer()

print()

my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()

print('\n2. ----------------------')

# syntax : module_name.ClassName
my_mustang = car_module.Car('ford', 'mustang', 2024)
print(my_mustang.get_descriptive_name())

print('\n3. ----------------------')

my_harrier = EC('tata', 'harrier', 2024)
print(my_harrier.get_descriptive_name())
my_harrier.battery.describe_battery()
my_harrier.battery.get_range()

print('\n4. ----------------------')
