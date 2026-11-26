# Assignment 3, Question 3
# Count vowels and consonants separately

from string import ascii_lowercase

text = input("Enter a notice or station name: ")
vowels = 0
consonants = 0
for character in text.lower():
    if character in "aeiou":
        vowels += 1
    elif character in ascii_lowercase:
        consonants += 1
print("English vowels:", vowels)
print("English consonants:", consonants)
