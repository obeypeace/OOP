# composition - instead of a class inheriting directly attributes and methods from a parent, 
# we instead create a class which contains 'has a' relationship with another class, rather than as 'is a'
# used for an attribute that needs to have its own method


#---------------------------------------------------------------------------------------------------------
# inheritance
#---------------------------------------------------------------------------------------------------------
class Vehicle:
    def __init__(self, color, power):
        self.color = color
        self.power = power
        
    def print_power(self):
        print(f"power is {self.power}")
        
    def __str__(self):
        return f"color: {self.color}, power: {self.power}"
        
class Motorbike(Vehicle):
    def __init__(self, color: str, power: int, max_speed: int):
        super().__init__(color, power)
        self.max_speed = max_speed
        
    def __str__(self):
        super().__str__() + f"max_speed: {self.max_speed}" # inheriting the parent __str__ method and modifyiing it for this subclass
        
bike = Motorbike("red", 125, 40)
print(vars(bike))
bike.print_power()

#---------------------------------------------------------------------------------------------------------
# composition
#---------------------------------------------------------------------------------------------------------
class Battery:
    def __init__(self, capacity, charges = 0):
        self.capacity = capacity
        self.charges = charges
        
    def __repr__(self):
        return f"{self.capacity}, {self.charges}"
        
class ElectricCar:
    def __init__(self, model):
        self.model = model
        self.battery = Battery(1.0)
        
    def drive(self):
        if self.battery.capacity < 10:
            print("not enough charge")
        else:
            self.battery.capacity -= 10
            
    def charge_car(self, cycles):
        for _ in range(cycles):
            if self.battery.capacity == 100:
                break
            self.battery.capacity += 10
        
tesla = ElectricCar("model s")
print(vars(tesla))
tesla.drive()
tesla.charge_car(3)
print(tesla.battery)


#---------------------------------------------------------------------------------------------------------
# inheritance and composition
#---------------------------------------------------------------------------------------------------------
class ComputerSystem:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        
    def __eq__(self, other):
        return self.name == other.name
    
# a = ComputerSystem("dell", 4000)
# b = ComputerSystem("mac", 4000)
# print(a==b)

class Laptop(ComputerSystem):
    def __init__(self, name, price, ports: dict):
        super().__init__(name, price)
        self.ports = ports
        
    def __eq__(self, other):
        return self.ports == other.ports
    
a = Laptop("hp", 900, {"usb": 3, "usb-c": 5})
b = Laptop("hp", 900, {"usb": 4, "usb-c": 6})
print(a==b)


#---------------------------------------------------------------------------------------------------------
# another example
#---------------------------------------------------------------------------------------------------------
class Address: # composition
    def __init__(self, street_address, city, country):
        self.street_address = street_address
        self.city = city
        self.country = country
        
    def __str__(self):
        return f"{self.street_address.title()} {self.city.title()}, {self.country.upper()}"
    
# ad1 = Address("oak st.", "oklahoma", "USA")
# ad2 = Address(*["tallow st.", "chicago", "USA"])
# print(ad2)
    
class Employee:
    def __init__(self, fname, lname, address, pay):
        self.fname = fname.title()
        self.lname = lname.title()
        self.address = Address(*address)
        self.pay = pay
        
    def __str__(self):
        return f"{self.fname}-{self.lname}, Address: {self.address.street_address} {self.address.city} - {self.address.country}, Pay: {self.pay}"
    
employee1 = Employee("fetty", "ban", ["oak st.", "oklahoma", "USA"], 5000)
print(employee1)
    

class Manager(Employee):
    def __init__(self, fname, lname, address, pay, years_as_manager):
        super().__init__(fname, lname, address, pay)
        self.years_as_manager = years_as_manager
        
    def __str__(self):
        return f"{self.fname}-{self.lname}, Address: {self.address.street_address} {self.address.city}, {self.address.country}, Pay: {self.pay}, Length_service: {self.years_as_manager}"

employee2 = Manager("fetty", "ban", ["oak st.", "oklahoma", "USA"], 5000, 20)
print(employee2)


class Engineer(Employee):
    def __init__(self, fname, lname, address, pay, specialism):
        super().__init__(fname, lname, address, pay)
        self.specialism = specialism
        
    def __str__(self):
        return f"{self.fname}-{self.lname}, Address: {self.address.street_address} {self.address.city}, {self.address.country}, Pay: {self.pay}, specialism: {self.specialism}"
    

employee3 = Manager("fetty", "ban", ["oak st.", "oklahoma", "USA"], 5000, "devOps")
print(employee3)