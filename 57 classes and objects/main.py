class person:
    name =  "Gaurav"
    occupation = "Software Developer"
    networth = 5000
    def info(self):
        print(f"{self.name} is a {self.occupation}")


a = person()
b = person()
c = person()
a.name = "Priyanshu"
a.occupation = "lad Chatta "
# print(a.name, a.occupation)

b.name = "Wajah Imran"
b.occupation = "ab kya hi bolu"
a.info()
b.info()
c.info()