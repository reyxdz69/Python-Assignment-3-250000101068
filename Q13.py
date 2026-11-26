# Assignment 3, Question 13
# Check the first and last character of a label

tag = input("Enter a batch tag: ")
character = input("Character to check at both ends: ")

if len(character) != 1:
    print("Enter exactly one character.")
else:
    print("Starts with it:", tag.startswith(character))
    print("Ends with it:", tag.endswith(character))
