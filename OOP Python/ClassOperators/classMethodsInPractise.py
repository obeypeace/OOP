# experimenting with class/instance attribute/method
class Employee:
    company = "HOP"
    bonus_amount = 500
    pay_rise_percent = 0.5
    
    @classmethod
    def change_bonus_amount(cls, new_amount) -> None:
        # changes the bonus amount
        if not isinstance(new_amount, int):
            raise ValueError("The new amount must be an integer")
        cls.bonus_amount = new_amount
        
    @classmethod
    def change_rise_percent(cls, rate) -> None:
        cls.pay_rise_percent = rate
        
    def __init__(self, name: str, pay: int, role: str):
        self.name = name
        self.pay = pay
        self.role = role
        
    def print_bonus_pay(self) -> None:
        # show employee pay, with added bonus
        print(f"Total payment of {self.name} is {self.pay + self.bonus_amount} : base_payment of {self.pay} with a bonus of {self.bonus_amount}")
        
    def increase_annual_pay(self) -> None:
        # increases pay by the pay_rise_percent
        self.pay *= self.pay_rise_percent
        
john = Employee("John", 4500, "software_engineer")
print(vars(john), john.company)

john.print_bonus_pay()
john.increase_annual_pay()

Employee.change_bonus_amount(700)
Employee.change_rise_percent(0.8)


#-------------------------------------------------------------------------------------------
# # class methods - focuses on modifying the attributes of the class level.
# cls - class method, self - instance method
#-------------------------------------------------------------------------------------------
class Laptop:
    brand = "dell"
    
    @classmethod
    def new_brand(cls, brand_name: str):
        # change brand if new brand passes validation
        if brand_name.isalpha() and len(brand_name) > 10:
            raise ValueError("The brand name must contain only strings and be less than 10 xters")
        else:
            cls.brand = brand_name
    
    def __init__(self, ram: str, processor: str):
        self.ram = ram
        self.processor = processor
        
laptop = Laptop("4gb", "intel 13")
laptop.brand
Laptop.new_brand("Macbooksssssssss")

