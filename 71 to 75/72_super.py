# class Parentclass:
#     def parent_method(self):
#         print("This is called parent method")

# class childClass(Parentclass):
#     def parent_method(self):
#         print("Gaurav")
#         super().parent_method()

#     def child_method(self):
#         print("This is called child method ")
#         super().parent_method()

# Child_object = childClass()
# Child_object.child_method()
# Child_object.parent_method()/

class Employee:
    def __init__(self, name ,id):
        self.name = name
        self.id = id

class progamer(Employee):
    def __init__(self, name, id, lang):
        super().__init__(name, id)
        self.lang = lang

p = Employee("Gaurav", 1200)
n = progamer("sarabh" , 1999 , "pyhon")
print(p.name)
print(p.id)
print(n.name)
print(n.id)
print(n.lang)