# static methods - used to provide some utility functions in the classes that dont require instance or specific data
# functions bundles into the class to give extra functinality. they dont have access to cls or self
# it basically takes the attributes of the class, modify it and then return it as a new attribute of the class
# in summary, static methods are used to build utility functions within classes
# static methods can not access or modify class state or instance state. they are self contained functions

class Shape:
    def __init__(self, height: int, width: int):
        self.height = height
        self.width = width
        self.area = self.calculate_area(height, width)
        self.perimeter = self.calculate_perimeter(height, width)
    
    @staticmethod
    def calculate_area(a: int, b: int) -> int:
        return a * b
    
    @staticmethod
    def calculate_perimeter(a: int, b: int) -> int:
        return a + b
    
rectangle = Shape(10, 5)
print(vars(rectangle))

import random
# ex: 2
class Employee:
    def __init__(self, first_name: str, last_name: str):
        self.first_name = first_name
        self.last_name= last_name
        self.email = self.create_email(first_name, last_name)
        self.userId = self.create_id(first_name, last_name)
        
    @staticmethod
    def create_email(a: str, b: str) -> str:
        return f"{a.lower()}.{b.lower()}@gmail.com"
    
    @staticmethod
    def create_id(a: str, b: str) -> str:
        num = random.randint(100, 999)
        return f"{num}_{b.lower()}"
    
john = Employee("john", "smith")
print(vars(john))


# Consider the following class with both a static method and instance method
class Tool:
    count = 0 
    def __init__(self, name):
        self.name = name
        Tool.count += 1
 
    def instance_method(self):
        return f"Instance method: {self.name}"
 
    @staticmethod
    def static_method():
        return f"Static method: Tool count is {Tool.count}"
 
tool1 = Tool("Hammer")
tool2 = Tool("Wrench")
 
result1 = tool1.instance_method()
result2 = Tool.static_method()
 
print(result1)
print(result2)


# ex 3:
from datetime import datetime

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        return f"{self.year} {self.make} {self.model}"

    def start_engine(self):
        return "Vroom! The engine is now running."
        
    #  Write your code here!
    @staticmethod
    def is_classic(car_year):
        current_year = datetime.now().year
        if car_year < current_year - 20:
            return True
        else:
            return False
            
Car.is_classic(1997)
Car.is_classic(2007)
