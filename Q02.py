# Assignment 3, Question 2
# Count the vowels in a station label

label = input("Enter a station label: ")
vowel_count = 0
for character in label.lower():
    if character in "aeiou":
        vowel_count += 1
print("English vowels:", vowel_count)
