import random
def check(com, user):
    if (com == user):
        return 0
    
    if(com == 0 and user == 1):
        return -1
    
    if(com == 1 and user == 2):
        return -1
    
    if(com == 2 and user == 0):
        return -1
    
    return 1

com = random.randint(0,2)
user = int(input("What you wanna choose Snake(0) , Water(1) or Gun(2):\n what you choose :"))

score = check(com, user)

print("You: " , user)
print("computer: ", com)

if(score == 0):
    print("Its a drow")
elif (score == -1):
    print("You Loose")
else:
    print("You Won!")