# PARAMETERIZED CONSTRUCTOR
#When the constructor accepts arguments along with self, it is known as parameterized constructor.
#These arguments can be used inside the class to assign the values to the data members.

class Person:
    def __init__(self,n,o): # to make a constructor
        print("Hey I am a developer")
        self.name = n
        self.occ = o   


    def info(self):
        print(f"{self.name} is a {self.occ}")

a = Person("Gaurav", "Developer")
b = Person("Divya" , "HR")
a.info()
b.info()
# print(a.name)
# a.name = "Divya"
# a.occ = "HR"
# a.info()


# DEFAULT CONSTRUCTOR
#When the constructor doesn't accept any arguments from the object and has only one argument, self, in the constructor, it is known as a Default constructor.

class Defaults:
    def __init__(self):
        print("animal crab belong to Crustaceans group")
obj1 = Defaults()