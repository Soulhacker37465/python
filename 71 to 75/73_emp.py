class Employee:
    def __init__(self, name):
        self.name = name
    name = "Gaurav"
    def __len__(self):
        i  = 0
        for c in self.name:
            i = i + 1
        return i
    def __str__(self):
     return f"The name of this Employee is {self.name} str"
    
    def __repr__(self):
     return f"The name of this Employee  ('{self.name}' ) repr"

    def __call__(self):
       print("I am a exellent man")