class Car:
    def __init__(self,brand,model):
        self.__brand = brand
        self.model = model

    def get_brand(self):
        return self.__brand + "!"
    
    def fuel_type(self):
        return "petrol or diesel"

    def info(self):
        return f"{self.__brand} {self.model}"

    
class electriccar(Car):
    def __init__(self,brand,model,battary_size):
        super().__init__(brand, model)
        self.size = battary_size

    def fuel_type(self):
        return "electric charge"

    def info(self):
        return f"{self.__brand} {self.model}"


my_tesla = electriccar("tesla", "electric 1.2 ", "30kw")
safari = Car("TATA", "safari")
print(safari.fuel_type())
# print(my_tesla.__brand)
print(my_tesla.fuel_type())
# a = Car("Suzuki", "F1")
# a.info()