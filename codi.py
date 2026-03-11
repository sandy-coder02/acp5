class Vehicle:
    def move(self):
        print("Vehicle is moving")

class Car(Vehicle):
    def move(self):
        print("Car is driving")

class Bike(Vehicle):
    def move(self):
        print("Bike is riding")

class Bus(Vehicle):
    def move(self):
        print("Bus is transporting passengers")


# Polymorphism
vehicles = [Car(), Bike(), Bus()]

for v in vehicles:
    v.move()