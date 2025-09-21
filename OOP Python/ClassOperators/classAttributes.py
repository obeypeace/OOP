# a class attribute belongs to the class not to the instance. each instance of the class will have access to this attribute.
# They are defined in the __init__ method of the class. These attributed can be altered.

class Motorbike:
    wheels = 2  # class attributes
    in_Stock = 0    # class attributes
    def __init__(self, power: int, color: str):
        self.power = power
        self.color = color
        Motorbike.in_Stock += 1
        
    def __str__(self):
        return f"This is a {self.color} bike with {self.power} power"
        
bike1 = Motorbike(125, "blue")
bike2 = Motorbike(300, "white")
print(bike1)

Motorbike.wheels
bike1.wheels = 5

#-------------------------------------------------------------------------------------------
# # class methods - focuses on modifying the attributes of the class level.
# cls - class method, self - instance method
#-------------------------------------------------------------------------------------------
class Motorbike:
    wheels = 2  # class attributes
    in_Stock = 0    # class attributes
    def __init__(self, power: int, color: str):
        self.power = power
        self.color = color
        Motorbike.in_Stock += 1
        
    def __str__(self):
        return f"This is a {self.color} bike with {self.power} power"
    
    @classmethod
    def set_new_wheels(cls, new_wheel: int): # cls refes tot he original claa Motorbike
        """sets a new value for the wheels class attribute - new_wheel"""
        if not isinstance(new_wheel, int):
            raise ValueError("Wheels have to be an integer number")
        cls.wheels = new_wheel
            
        
bike1 = Motorbike(125, "blue")
bike2 = Motorbike(300, "white")
Motorbike.set_new_wheels(4)

Motorbike.wheels
bike1.wheels = 5