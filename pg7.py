# Polymorphism
class Vehicle: 
    def start(self): 
        print("The vehicle is starting") 

class Car(Vehicle): 
    def start(self): 
        print("The car starts with a quiet engine") 

class Truck(Vehicle): 
    def start(self): 
        print("The truck starts with a loud rumble") 

vehicles = [Car(), Truck(), Vehicle()] 
for vehicle in vehicles: 
    vehicle.start()