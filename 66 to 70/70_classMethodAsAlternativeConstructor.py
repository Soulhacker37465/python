class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def fromstr(cls, string):
        # jab sreing me cheeze di gayi ho tab hum class method alternative constructor ka use karte hi jisme hum string ko split karke fir use aage proceed karate hai 
        return cls(string.split("-")[0], int(string.split("-")[1]))

e1 = Employee("Gaurav" , 120000)
print(e1.name)
print(e1.salary)

string = "saurav-130000"
e2 = Employee.fromstr(string)
print(e2.name)
print(e2.salary)

# Another example 
class person:
    def __init__(self, name, age):
        self.name =  name 
        self.age = age

    @classmethod
    def fromunder(cls , string):
        return cls(string.split(",")[0] , int(string.split(",")[1]))
    

person = person.fromunder("Don doe,30")
print(person.name , person.age)
