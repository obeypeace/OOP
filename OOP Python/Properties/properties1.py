# properties are used to basically regulate how attributes are set, deleted and accessed
# they give more control
# prope consist of 3 entities
# 1. getters - allows us access information
# 2. setters - allows us to set data and use viz
# 3. allows us to delete data and execute logic

# using normal attribute will not be updated when chanes are made to the attribute

#---------------------------------------------------------------------------------------------
# diff btw prop and attribute
#---------------------------------------------------------------------------------------------
# using an attribute
class Employee:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
        self.email = f"{fname}.{lname}@mail.com"
        
john = Employee("john", "peace")
john.lname = "Jones" # changing the lname will not be effected in the self.email
# self.email will still retain the old values

print(john.email)


# using a property
# note that property is not called with () as a method is usally called
class Employee:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname
        #self.email = f"{fname}.{lname}@mail.com"
        
    @property
    def email(self):
        return f"{self.fname}.{self.lname}@gmail.com"
    
    @property
    def fullname(self):
        return f"{self.fname} - {self.lname}"
        
john = Employee("john", "peace")
print(john.email)
print(john.fullname)# john.peace@gmail.com
john.lname = "Jones" 
print(john.email)
print(john.fullname)# john.Jones@gmail.com


#---------------------------------------------------------------------------------------------
# property setter
#---------------------------------------------------------------------------------------------
class Employee:
    def __init__(self, fname, lname, age):
        self.fname = fname
        self.lname = lname
        self._age = age

        
    @property
    # age is a private attribute and can only be assessed using a getter as seen below
    def age(self):
        return self._age
    
    @age.setter
    # age is a private attribute and can only be changed using a setter as seen below
    def age(self, new_age):
        if isinstance(new_age, int):
            if new_age >= 18 and new_age <= 65:
                self._age = new_age
                return
            else:
                raise ValueError(f"new age must be between 18 - 65")
        else:
            raise ValueError(f"new age must be an integer")
        
    @age.deleter # to delete an attribute
    def age(self):
        self._age = None
       
    @property
    def email(self):
        return f"{self.fname}.{self.lname}@gmail.com"
    
    @property
    def fullname(self):
        return f"{self.fname} - {self.lname}"
        
john = Employee("john", "peace", "v9")
print(john.age)
john.age = 33
del john.age


#---------------------------------------------------------------------------------------------
# property setter 2
#---------------------------------------------------------------------------------------------
class Climber:
    default_grade = "v1"
    def __init__(self, fname, lname, max_grade):
        self.fname = fname
        self.lname = lname
        self._max_grade = max_grade
        
    @property
    def max_grade(self):
        return self._max_grade
    
    @max_grade.setter
    def max_grade(self, new_grade):
        if new_grade[0] == "v" and new_grade[1:].isdigit():
            self._max_grade = new_grade
            return
        raise ValueError(f"new_grade must start with v and end with a max digit of 9")
        
    @max_grade.deleter # to delete an attribute
    def max_grade(self):
        self._max_grade = Climber.default_grade
        
adam = Climber("Adam", "Ondra", "v9")
print(adam.max_grade)
adam.max_grade = "g9"
del adam.max_grade

p = "v23"
print(p[1:].isdigit())
 