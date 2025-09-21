# diff btw function/method/attributes

# method are used to modify a function/class. Actions that the instances can do
my_list = [1,2,3]
my_list.append(4)
print(dir(my_list))

from datetime import datetime
dt = datetime.now()
# attribute simply means a little bit of information about the object
print(dt.day, dt.month, dt.year)

# attribute can be used to access the info unique to each instance

# class - a template that describes everything about the things we make with the template
# instance - the things we make with the template

# creating a simple class
class Person:
    ...
    
person1 = Person()
person2 = Person()

print(person1)
print(person2)

class Car:
    ...
    
car1 = Car()
car2 = Car()