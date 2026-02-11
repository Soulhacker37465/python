# F-strings (f character preceding the string literal). The primary focus of this mechanism is to make the interpolation easier.When we prefix the string with the letter 'f', the string becomes the f-string itself. The f-string can be formatted in much same as the str.format() method. The f-string offers a convenient way to embed Python expression inside string literals for formatting.



# letter = "Hey my name is {1} and I am from {1}"
country = "India"
name = "Gaurav"

# print(letter.format(country, name))
print(f"Hey my name is {name} and I am from {country}")
print(f"We use f-strings like this: Hey my name is {{name}} and I am from {{country}}")
price = 49.09999
txt = f"For only {price:.4f} dollars!"
print(txt)
# print(txt.format())
print(type(f"{2 * 30}"))
