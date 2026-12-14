# Write a program to create a dictionary of Hindi words with values as their English
# translation. Provide user with an option to look it up!

dictionary = {
    "pankha": "fan",
    "dabba": "box",
    "vastu": "item",
    "pustak": "book",
    "paani": "water"
}

word = input("Enter Hindi word: ")

if word in dictionary:
    print("English meaning:", dictionary[word])
else:
    print("Word not found in dictionary.")
