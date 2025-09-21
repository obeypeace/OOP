# __bnbn__ - magic/dunder methods used at the backend of python classes to add special functionalities to classes
"""
calling print() on an object - calls the magic method: __str__
printing - __str__, __repr__
length - __len__
addition - __add__
comparison - __eq__, __lt__, __gt__
"""


#-------------------------------------------------------------------------------------------
# # example 1 print methods
# __str__ human redable, __repr__: used mostly by developers
#-------------------------------------------------------------------------------------------
class Ship:
    def __init__(self, crew: int, length: int):
        self.crew = crew
        self.length = length
        
    # def __str__(self):
    #     return f"This ship with length {self.length} has {self.crew} crews"
    
    def __repr__(self):
        return f"length {self.length}, {self.crew} crews"
    
ship = Ship(5, 46)
ship2 = Ship(2, 100)
print(ship) # __str__ can be used to modify the print statement of this
ships = [ship, ship2] # __repr__ is needed to modify the default print statement for a list/tuple
print(ships)

# anotherexample
class Actor:
    def __init__(self, first, last, movie):
        self.first = first
        self.last = last
        self.movie = movie
        
   
    #  Write your code here!
    def __str__(self):
        return f"{self.first} {self.last} - {self.movie}"
        
    def __repr__(self):
        return f"{self.first[0]} {self.last}"
        
a = Actor("Cillian", "Murphy", "Oppenheimer")
print(str(a))
print(repr(a))

#-------------------------------------------------------------------------------------------
# comparism operators
# == : __eq__
####3 != : __ne__ 
# > : __gt__
# < : __lt__ 
# >= : __ge__ 
# <= : __le__
#-------------------------------------------------------------------------------------------
class House:
    def __init__(self, bedrooms):
        self.bedrooms = bedrooms
        
    def __eq__(self, other):
        try:
            return self.bedrooms == other.bedrooms
        except AttributeError:
            raise ValueError("Only houses can be compared")
    
    def __gt__(self, other) -> bool:
        return self.bedrooms > other.bedrooms
    
    def __lt__(self, other) -> None:
        val =  self.bedrooms < other.bedrooms
        return f"Result: {val}"
    
    def __repr__(self):
        return str(self.bedrooms)
        
house1 = House(4)
house2 = House(7)
print(house1)
print(house1 == house2)
print(house1 > house2)
print(house1 < house2)

#-------------------------------------------------------------------------------------------
# # example 3 
#-------------------------------------------------------------------------------------------
# len() - __le__
# + -> __add__

class Plane:
    def __init__(self, seats, length):
        self.seats = seats
        self.length = length
        
    def __len__(self):
        return self.length
    
    def __str__(self):
        return f"The plane has a capacity of {self.seats} with a {self.length} length"
    
plane = Plane(300, 80)
print(plane)
print(len(plane))


class Shape:
    def __init__(self, height, width):
        self.height = height
        self.width = width
        
    def __add__(self, other):
        print(self, other)
        combined_h = self.height + other.height
        combined_w = self.width + other.width
        return Shape(combined_h, combined_w)
        #return (combined_h, combined_w)
    
a = Shape(3, 19)
b = Shape(14, 3)
print(vars(c))
c = a + b
        