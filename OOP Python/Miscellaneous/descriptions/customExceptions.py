"""
descriptors - enables granular control over setting, getting and deleting
a descriptor classd efines __get__, __Set__, __del__
we inherit this from the class ans we get the behaviour
"""

class ReadOnlyValue:
    def __init__(self, value):
        self.value = value
        
    def __get__(self, instance, owner):
        return self.value
    
    def __set__(self, instance, value):
        return ValueError(f"set a new value for my_value")
    
    def __get__(self, instance, owner):
        return self.value
    
class SomeClass:
    my_value = ReadOnlyValue(1234)
    
x = SomeClass()
print(x.my_value)


roast = [1, 3, 5]
a = 8
if a in roast:
    pass
else:
    roast.append(a)
    
