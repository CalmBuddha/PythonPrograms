# Use another module inside this module by using absolute import
from my_package.customer import contact


def calc_sales():
    pass


def calc_tax():
    pass


contact.get_name()
