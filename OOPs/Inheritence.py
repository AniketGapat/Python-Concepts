class Car:
    color = "White"

    @staticmethod
    def start():
        print("Car Started")

    @staticmethod
    def stop():
        print("Car Stopped")

class TataCars(Car):
    def __init__(self, name):
        self.name = name
        
class Nexon(TataCars):
    def __init__(self, name, type):
        super().__init__(name)
        self.type = type

# SINGLE Inheritence program

car1 = TataCars("Nexon")
car2 = TataCars("Punch")

car1.start()
print(car1.color, car1.name)
car1.stop()

car2.start()
print(car2.color, car2.name)
car2.stop()

# Multilevel Inheritence program

car3 = Nexon("Nexon", "Diesel")
car3.start()
print(car3.color, car3.name, car3.type)
car3.stop()

# Multiple Inheritence program

class A:
    varA = "Welcome to Class A"

class B:
    varB = "Welcome to Class B"

class C(A, B):
    varC = "Welcome to Class C"

c1 = C()

print(c1.varA)
print(c1.varB)
print(c1.varC)