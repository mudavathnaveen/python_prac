from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def fuel(self):
        pass

class Car(Vehicle):
    def fuel(self):
        print("Petrol")

class Bike(Vehicle):
    def fuel(self):
        print("Petrol")

c = Car()
b = Bike()

c.fuel()
b.fuel()