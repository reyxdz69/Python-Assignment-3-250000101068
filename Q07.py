# Assignment 3, Question 7
# Count digits, letters and special characters

station_tag = input("Enter a sensor tag: ")
digits = 0
letters = 0
special = 0
spaces = 0

for character in station_tag:
    if character.isdigit():
        digits += 1
    elif character.isalpha():
        letters += 1
    elif character.isspace():
        spaces += 1
    else:
        special += 1

print("Digits:", digits)
print("Letters:", letters)
print("Special characters:", special)
print("Whitespace characters:", spaces)
