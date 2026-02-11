class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Don", 80)
print(p.__dict__) 
         #{'name': 'Don', 'age': 80} --- dictionary for instance variables ---list me print ho jayenge saree element is method se 


print(help(Person))
        # The help is used to get Help documentation for an object including a description of its attributes and method.