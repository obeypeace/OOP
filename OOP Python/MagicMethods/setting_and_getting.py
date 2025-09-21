class Employee:
    company = "El-roi"
    
    def __init__(self, name, age):
        self._data = {"name":name, "age":age, "company":Employee.company}
        
    def __getitem__(self, key):
        if key in self._data:
            return self._data[key]
        else:
            raise KeyError(f"The value does not exist")
        
    def __setitem__(self, key, new_value):
        if key == "age":
            if not isinstance(new_value, int):
                raise TypeError(f"The new value must be an interger")
    
        if key == "name":
            if not isinstance(new_value, str):
                raise TypeError(f"The new name must be a string")
    
        if key not in self._data:
            print("new key is being added to the dictionary")
        
        self._data[key] = new_value
        
        
        
john = Employee("John", 35)
print(john._data)
print(john["age"]) # calls __getitem__
john["tool"] = 70 # calls __Setitem_

print(vars(john))