
def func1():
    try:
        l = [1,3,4,5,7]
        i = int(input("Enter The Index: "))
        print(l[i])
        return 1
    except:
        print("Some Error Executed")
        return 0
    
    finally:
        print("I am always Executed")

x = func1()
print(x)