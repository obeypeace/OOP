# method - is a function attached to a class, can only be used by the class instance
# it looks like a normal function 
# but it is diff in the sense that we give self as the first arguement

class Person:
    name = "Peace"
    age = 23
    
    def print_age(self):
        print(f"Age is {self.age}")
        
    def set_new_age(self, new_age: int):
        self.new_age = new_age
        print(f"New age is {new_age} from {self.age}")
    
john = Person()
john2 = Person()

john.age = 100
john.print_age()
john2.print_age()

john2.set_new_age(55)

# quiz
class Train:
    cars = 40
    car_capacity = 50
    
    def print_no_cars(self):
        print(f"The  number of cars is {self.cars}")
    
    def capacity(self):
        total_capacity = self.cars * self.car_capacity
        print(f"The total capacity is {total_capacity}")
        
train1 = Train()
train2 = Train()

train1.print_no_cars()
train2.capacity()