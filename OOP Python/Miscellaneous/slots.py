# slots allow us to lock/limit the attributes permitted for a particular class

# color, make, model
class Car:
    __slots__ = ["color", "make", "model", "seats"] # list of attributes permitted for a class
    def __init__(self, color, model, make):
        self.color = color
        self.model = model
        self.make = make
        
car1 = Car("red", "gmc", "veery nice one")
car1.seats = 5 # new attribute added to the class
car1.seat_type = "leather" # new attribute will not be added because of slots