# def double(x):
#     return x*2

def appl(fx, value):
    return 9 + fx(value)

double = lambda x: x*3
cube = lambda x: x*x*x
avg = lambda x,y,z: (x+y+z)/3

# print(double(6))
# print(cube(8))
# print(avg(4,8,6))
print(appl(lambda x: x*x*x, 2))