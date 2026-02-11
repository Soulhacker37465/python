x = int(input("Enter the value of x : "))
match x:
    case 0:
        print("x is Zero")
    case 4:
        print("X is 4")

    case _:
        print("x is random ",x)    