# Assignment 3, Question 19
# Count each character with a dictionary

tag = input("Enter a tag to inspect: ")
frequency = {}

for character in tag:
    frequency[character] = frequency.get(character, 0) + 1

for character, count in frequency.items():
    print(f"{character!r}: {count}")
