# Assignment 3, Question 5
# Check a phrase for palindrome symmetry

phrase = input("Enter a word or phrase: ")
cleaned = "".join(character for character in phrase.casefold() if character.isalnum())

if not cleaned:
    print("Enter at least one letter or digit.")
elif cleaned == cleaned[::-1]:
    print("Palindrome (ignoring case, spaces and punctuation).")
else:
    print("Not a palindrome.")
