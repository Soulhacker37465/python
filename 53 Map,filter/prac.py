def cube(x):
    return x * x * x

print(cube(3))

l = [1, 2, 3, 4, 5, 6]
newl = []

for items in l:
    newl.append(cube(items))

newl = list(map(cube,l))
print(newl)