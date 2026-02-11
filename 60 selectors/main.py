class Myclass:
    def __init__(self, value):
        self._value = value

    def show(self):
        print(f"value is {self._value}")


# GETTER
# Getters in Python are methods that are used to access the values of an object's properties. They are used to return the value of a specific property, and are typically defined using the @property decorator. 

    @property           
    def ten_value(self): 
        return 10* self._value 


#SETTER
#It is important to note that the getters do not take any parameters and we cannot #set the value through getter method.For that we need setter method which can be #added by decorating method with @property_name.setter
    @ten_value.setter           
    def ten_value(self, new_value): 
        self._value = new_value/10
        
    

obj = Myclass(10)
obj.ten_value = 56 
print(obj.ten_value)
obj.show()