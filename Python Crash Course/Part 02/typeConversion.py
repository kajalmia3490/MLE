'''Type conversion in Python is the process of changing a value from one data type to another (such as converting a string into an integer)'''

# Type conversion and casting
age = input("Enter your age: ")
print(age, type(age))

print(2 + 3.5) # implicit (by default)

new_age = int(age) + 1 # explicit (by programmer)
print(new_age)

print(4 + int(3.5)) # doesn't count decimal number here