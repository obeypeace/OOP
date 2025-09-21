# implementing method resolution and multiple inheritance

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def say_hello(self):
        return f"say hello"
    
    def __str__(self):
        return self.say_hello()
    
class Londoner:
    def __init__(self, area):
        self.area = area
    
    def say_hello(self):
        return f"say hello"
    
    def __str__(self):
        return self.say_hello() 
    
class LondonPerson(Person, Londoner):
    def __init__(self, name, age, area):
        super().__init__(name, age)
        Londoner.__init__(self, area)

    
    
john = LondonPerson("john", 47, "chelsea")
print(LondonPerson.__mro__) # duplicates are handles by making use of inherited methods in the order they came from
print(john.say_hello())
        