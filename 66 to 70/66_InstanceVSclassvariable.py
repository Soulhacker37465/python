class Employee:
    companyName = "Apple"  #  Class lavel variable  #
    noOfEmployees = 0

    def __init__(self, name):
        self.name = name
        self.raise_amount = 0.02
        Employee.noOfEmployees +=1

    def showdetails(self):
        print(f"The name of the Employee is {self.name} and the raise amount in {self.noOfEmployees} sized {self.companyName} is {self.raise_amount}")

# Employee.showdetails(emp1)
emp1 = Employee("Gaurav")
emp1.raise_amount = 0.3      #  Instance variable Change  #

emp1.companyName = "apple India"
emp1.showdetails()
Employee.companyName = "Google"
print(Employee.companyName)
emp2 = Employee("Saurav")
emp2.showdetails()