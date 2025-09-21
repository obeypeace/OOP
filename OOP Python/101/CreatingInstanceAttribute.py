class Person:
    ...
    
john = Person()
john.name = "John" # giving this instance an attribute
john.age = 30
print(john.name)
print(john.age)

# . is used to extract the attribute of an instance/an object
# attributes can be redefined
john.age = 20


# another way of setting attributes
class House:
    bedrooms = 4
    doors = 16
    
myHouse = House()
print(dir(myHouse))
print(myHouse.doors)

myHouse.doors+=3