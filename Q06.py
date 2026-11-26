# Assignment 3, Question 6
# Count uppercase and lowercase characters

label = input("Enter the label as printed: ")
uppercase = 0
lowercase = 0
for character in label:
    if character.isupper():
        uppercase += 1
    elif character.islower():
        lowercase += 1
print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
