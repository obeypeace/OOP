# constructor - is a special method used to initialize objects of a class when they are created
# whenever we create a new class instance, a method called __new__ alloctes memory and creates the instance
# the constructor __init__ is called

class Person:
    def __init__(self, age: int, name: str, gender: str, country: str = "Poland"):
        self.age = int(age) # same as saying john.age = age
        self.name = name.title()
        self.gender = gender
        self.country = country
        
    def details(self):
        print(f"Name: {self.name}, age: {self.age}, gender: {self.gender}, country: {self.country}")
    
john = Person(30, "John", "M")
john.details()

print(vars(john)) # vars returns all the attributes of an instance as a dictionary


#----------------------------------------------------------------------------------------------------------
# constructing a car class
#----------------------------------------------------------------------------------------------------------
class Car:
    """A template to resemble a car"""
    
    def __init__(self, color: str, power: str) -> None:
        if color not in ["blue", "red", "yellow"]:
            self.color = "White"
        else:
            self.color = color.title()
        #self.color = color.title()
        self.power = power
        
    def change_color(self, new_color) -> None:
        self.color = new_color
        
    def save_details(self) -> None:
        """Write details to txt file"""
        write_string = f"color: {self.color}, power: {self.power}\n"
        with open('carlog.txt', mode='a') as file:
            file.write(write_string)
        print("written to file")
        
car1 = Car("red", "600HP")
car2 = Car("black", "450HP")
print(vars(car2))
car1.change_color("pink")
car1.save_details()

#----------------------------------------------------------------------------------------------------------
# constructing a car class
#----------------------------------------------------------------------------------------------------------
class Computer:
    def __init__(self, ram: int, processor: str, platform: str):
        self.ram = ram
        self.processor = processor
        self.platform = platform
        
computer1 = Computer(2048, "mac", "fill")
print(vars(computer1))

#----------------------------------------------------------------------------------------------------------
# constructing a climber class
#----------------------------------------------------------------------------------------------------------
climbers = []

class Climber:
    def __init__(self, name: str, height: int) -> None:
        self.name= name.title()
        self.height = height
        climbers.append(self.name)
        print(climbers)
        
climber1 = Climber("peace", 120)
climber2 = Climber("joy", 120)
climber3 = Climber("love", 120)
climber4 = Climber("sog", 120)
print(vars(climber1))
climber4.list_append()
print(climbers)
        