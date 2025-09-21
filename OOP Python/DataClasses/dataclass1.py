"""
when creating a dataclass, several aspects are created automatically:
__init__
__repr__
__eq__
automatic hashing based on attributes

- dataclasses are mostly used for simple, data-driven purposes. methods are best used for fill-fledged classes
"""

from dataclasses import dataclass, field

@dataclass(frozen=True) # makes the class fields immutable when set to true
class Person:
    name: str
    age: int
    
john = Person("John", 25)
print(john)


@dataclass
class Car:
    make: str
    year: int
    mileage: int = 0 # default
    
car1 = Car("HOnda", 2025)
car1.mileage = 1000


@dataclass
class Shape:
    height: int
    width: int
    area: int = field(init=False) # looks invisible until you initialize it later
    
    def __post_init__(self): # little bit like __init__, waits for the instance to be created, 
        # then calc the value of the field(init=false) values. then you can access self.area using print()
        self.area = self.width * self.height
    
a = Shape(10, 7)
print(a)
a.area = 70 # initialized here

#----------------------------------------------------------------------------------------------
# advanced data class
#----------------------------------------------------------------------------------------------
@dataclass
class Dog:
    breed: str
    color: str
    
    def bark(self):
        print(f"woof!")
        
    # over-riding the __eq__
    def __eq__(self, other):
        return self.breed == other.breed
        
dog1 = Dog("beatt", "brown")
dog2 = Dog("beatts", "brown")

print(dog1==dog2)

# using default_factory
@dataclass
class Employee:
    name: str
    role: str
    skills: list = field(default_factory=list) # initilizing it as an empty list
    
mary = Employee("Mary", "Engineer")
print(mary)
mary.skills.append("cyber security")

# inheritance with dataclass
@dataclass
class Animal:
    name: str
    species: str
    
    def hello(self):
        print("meow")
    
@dataclass
class Cat(Animal):
    # no need to use super() to access the attributes/methods of the parent class
    lives: int
    
cat1 = Cat("felix", "siamese", 9)
cat1.hello()



# stop and code
@dataclass
class Camera:
    brand: str
    lens: int
    shots_taken: int = 0
    
cam = Camera("cameo", 3)
print(cam)
cam.shots_taken += 39


@dataclass
class Camera:
    brand: str
    lens: int
    shots_taken: int = field(default_factory=set)
    
    def max_shots(self):
       return max(self.shots_taken)
        
            
    
cam = Camera("cameo", 3)
print(cam)
cam.shots_taken.add(6)
cam.shots_taken.add(1)
cam.shots_taken.add(10)
cam.shots_taken.add(11)
cam.shots_taken.add(2)

cam.max_shots()



# --------------- example 4
@dataclass
class Person:
    first_name: str
    last_name: str
    nickname: Optional[str] = None
    full_name: str = field(init=False)
    
    def __post_init__(self):
        self.full_name = f"{self.first_name} {self.last_name}"
        
        if self.nickname == None:
            self.nickname = self.first_name
            
person = Person(first_name="John", last_name="Doe")
print(person.full_name)
print(person.nickname)