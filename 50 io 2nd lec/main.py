f = open('myfile.txt', 'r')
i = 0
while True:
    i = i + 1
    line = f.readline()
    break
    m1 = int(line.split(",")[0])
    m2 = int(line.split(",")[1])
    m3 = line.split(",")[2]
    print(f"Marks of Student {i} in math is: {m1*2}")
    print(f"Marks of Student {i} in English is: {m2*2}")
    print(f"Marks of Student {i} in Science is: {m3*2}")

    
    print(line)


f = open('myfile2.txt','w')
lines = ['line 1\n', 'line 2\n', 'line 3\n']
f.writelines(lines)
f.close()