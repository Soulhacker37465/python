class Employee:
    def __init__(self, name, id):
        self.name = name 
        self.id = id

    def showDetails(self):
        print(f"The name of employee : {self.name} is {self.id}")


class programmer(Employee):
    def showLanguage(self):
        print("The default language is python")

e = Employee("Gaurav Das", 420)
e.showDetails()
e1 = programmer("saurav Das", 4420)
e1.showDetails()
e1.showLanguage()