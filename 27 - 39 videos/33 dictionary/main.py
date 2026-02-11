# dic = {
#     643 : " Gaurav",
#     345 : "Neha",
#     32 : "Ramlaal",
#     346 : "mohan",
#     347 : "Vartika"
# }
# print(dic[345])

info = {'name':'Karan', 'age':19, 'eligible':True}
# print(info)

# error through karega 
# print(info['name2'])

# error through nahi karega // none dega output me
# print(info.get('name2'))

# print(info.keys())
# print(info.values())

for key in info.keys():
    print(f"The value corresponding to the key {key} is {info[key]}")

# print(info.items())
