# Assignment 3, Question 11
# Count occurrences of one character

tag = input("Enter the full packet tag: ")
character = input("Enter one character to count: ")
if len(character) != 1:
    print("Enter exactly one character.")
else:
    print(f"Occurrences of {character!r}: {tag.count(character)}")
