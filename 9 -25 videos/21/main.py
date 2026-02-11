# def average(a=9, b=1):
#     print("The Average is ", (a+b)/2)

# average(b=5)

# def name(fname, mname , lname ):
#     print("Hello", fname ,mname ,lname)

# name("amy", "agarwal", "jain")    

def average(*numbers):
    avg = 0
    for i  in numbers :
        avg = avg + i
    print("Average is ", avg / len(numbers))
    # return avg
    return avg/ len(numbers)

c = average(5, 6 ,11,44, 8, 9) 
print(c)
