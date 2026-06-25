'''composition & component
the compisition design pattern is a principle is OOP where a class is constructed from other classes by creating instance of those classes as attributes
Instead of inherting behaviour from parent class, a class delegates responsibility its components.
1. Definition: A complex object is built by combining several simpler, existing objects(components)

2. Focus: It defines the structure of a system using run-time relationships (object holding references to other objects).

3. Advantage: The design is highly flexible. You can easily swap out components at runtime or add new components without modifying the composite class,
adhering to the Open/Closed principle (OCP).
'''
class Engine:
    def start(self):
        return "Engine started successfully"
class Wheels:
    def rotate(self):
        return "Wheels running"
class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model

        self.engine = Engine()

        self.wheels = [Wheels() for _ in range(4)]

    def drive(self):
        engine_status = self.engine.start()
        wheel_status = self.wheels[0].rotate()

        return f"The {self.make} {self.model} is driving: {engine_status} and {wheel_status}"

my_car = Car("BMW", "M5 Competition")
print(my_car.drive())

print(my_car.engine.start)


'''Sub Topic 2: Has-A Relationship
class A(B): A IS-A B
class X(Y): X IS-A Y


self.engine = Engine()      Car HAS-A Engine
self.wheels = Wheels()      Car HAS-A Wheels


Sub Topic 3: Creating composite objects
'''