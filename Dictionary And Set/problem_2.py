# Write a Python program to create an empty dictionary and store 
# the names of four students as keys and their favourite programming languages as values.
# Take the names and languages as input from the user and display the final dictionary.

s = {}

for i in range(4):
    n = input("Enter your name: ")
    l = input("Enter your favourite language: ")
    s[n] = l

print(s)
