# Parent Class: Vehicle
class Vehicle:
    def move(self):
        # This method will be overridden in each subclass
        pass


# Car Class
class Car(Vehicle):
    def move(self):
        print("🚗 The car is driving on the road.")


# Plane Class
class Plane(Vehicle):
    def move(self):
        print("✈️ The plane is flying in the sky.")


# Boat Class
class Boat(Vehicle):
    def move(self):
        print("🚤 The boat is sailing on the water.")


# Bicycle Class
class Bicycle(Vehicle):
    def move(self):
        print("🚴 The bicycle is pedaling along the path.")


# Creating objects
car = Car()
plane = Plane()
boat = Boat()
bicycle = Bicycle()

# Using the same method name but getting different behaviors
vehicles = [car, plane, boat, bicycle]

for v in vehicles:
    v.move()  # Polymorphism in action
