# countries = ("spain", "Itly", "India", "England", "Germany")
# print(countries)
# temp = list(countries)
# temp.append("Russia")      #Add Item
# temp.pop(3)                #remove item
# temp[2] = "Finland"         #Change item
# countries =  tuple(temp)
# print(countries)


             #merge

# countries = ("Pakistan", "Afghanistan", "Bangladesh", "ShriLanka")
# countries2 = ("Vietnam", "India", "China")
# southEastAsia = countries + countries2
# print(southEastAsia)



Tuple1 = (0, 1, 2, 3, 2, 3, 1, 3, 2, 3, 3)
# res = Tuple1.count(3)
# print('Count of 3 in Tuple1 is:', res)
res = Tuple1.index(3,4)
print('index of 3 in Tuple1 is:', res)