# Assignment 3, Question 12
# Find first and last character positions

tag = input("Enter a route tag: ")
character = input("Character to locate: ")

if len(character) != 1:
    print("Enter exactly one character.")
else:
    first = tag.find(character)
    if first == -1:
        print("Character is absent.")
    else:
        print(f"First index: {first}")
        print(f"Last index: {tag.rfind(character)}")
