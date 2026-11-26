# Assignment 3, Question 18
# Find the longest word in a sentence

from string import punctuation

sentence = input("Enter a sentence: ")
words = [word.strip(punctuation) for word in sentence.split()]
words = [word for word in words if word]

if words:
    longest = max(words, key=len)
    print(f"Longest word: {longest} ({len(longest)} characters)")
else:
    print("No words found.")
