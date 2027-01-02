# ----------------------------
# ABSTRACTION
# ----------------------------
# Abstraction means hiding complex implementation details
# and exposing only the essential functionality to the user.
#
# If a method inside an abstract class has no implementation,
# it is automatically treated as an abstract method.
# ----------------------------


from abc import ABC, abstractmethod


print('\n1. ----------------------')


class InvalidOperationError(Exception):
    pass


class Stream(ABC):
    def __init__(self):
        self.opened = False

    @abstractmethod 
    def read(self):
        pass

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


print('\n2. ----------------------')


class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass


class Car(Vehicle):
    def start_engine(self):
        print("Car engine started")


class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started")


c = Car()
b = Bike()

c.start_engine()
b.start_engine()
