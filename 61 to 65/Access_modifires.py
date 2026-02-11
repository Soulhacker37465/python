
#            #  public access specifire in python
# class Employee:
#     def __init__(self):
#         self.name = "harry"

# a = Employee()
# print(a.name)


#            # Private access modifire
# class Employee:
#     def __init__(self):
#         self.__name = "harry"

# a = Employee()
# # print(a.__name) #cannot be access directly
# print(a._Employee__name) # can access with indirectly becouse of name mangling


                    #Protected Access Modifire
class Student:
    def __init__(self):
        self._name = "Gaurav"

    def _funName(self):            #protected method
        return "Code With Chintu"
    
class Subject(Student):    #inheritance
    pass

obj = Student()
obj1 = Subject()

# calling by object of student class
print(obj._name)
print(obj._funName())

#calling by object of student childclass
print(obj1._name)
print(obj1._funName())
