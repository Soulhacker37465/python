def calculateGmean(a, b):
    mean = (a*b)/(a+b)
    print(mean)

def isGreater(a, b):
    if(a>b):
        print("first number is greater")
    else:
        print("second number is graeter")


a = 9
b = 8
calculateGmean(a, b)
isGreater(a, b)

# c = 6
# d = 8
# isGreater(c, d)  
# calculateGmean(c, d)