# the defaul constructor __init__ might be too rigid for some processes
# in this case we use a class method to to instantiate an instance,
# so the class method is engineered to call the class while passing in predetermined value to tis own __init__ method
from datetime import datetime

class Person:
    def __init__(self, name: str, age: str):
        self.name = name
        self.age = age
        
    # case study, pass in a birth year, and calc the aga automatically
    @classmethod
    def cal_age(cls, name, birth_year):
        current_yr = datetime.now().year
        return cls(name, current_yr - birth_year)  
    
    def __str__(self):
        return f"{self.name} is {self.age} years old" 
        
john = Person("john", 24)
new_person = Person.cal_age("mary", 1999)
print(new_person)

"""
N.B the birth_yr is simply the same as age even though the name is different
"""

class Employee:
    bonus = 5000
    all_names = []
    
    def __init__(self, name: str, pay: int):
        self.name = name
        self.pay = pay
        Employee.all_names.append(self.name)  # Correct way to reference class variable
    
    def pay_rise(self):
        """A method that increases the employee's pay by the bonus amount."""
        self.pay += Employee.bonus 


class Python:
    version = 3.9
    
    def __init__(self, libraries: list):
        self.libraries = libraries
        
    
    #  Write your code here!
    @classmethod
    def change_version(cls, new_version):
        if not isinstance(new_version, float):
            raise ValueError("The new_version must be a float")
        cls.version = new_version
        
instance = Python(["Pandas", "Seaborn"])
Python.change_version("three.ten")
