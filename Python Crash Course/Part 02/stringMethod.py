'''A string (str) in Python is a data type used to store and represent text—any sequence of characters enclosed in quotes.'''

name = "Kajal Mia"
grade = 'A'

# string operations
'''string => immutable value'''
# print(name.upper())
# print(name.lower())
# print(name)

# find
print(name.find("Mia")) # index => position and index starts from 0, position starts from 1
print(name.find("K")) # 0
# if show -1 value, it doesn't exist in called variable
print(name.find("y")) # -1 (doesn't exit this value)

# replace
print(name.replace("Kajal Mia", "Developer"))
print(name.replace("Kajal", "Atiqur"))

# check for presence
print("K" in name) # True
print("F" in name) # False
