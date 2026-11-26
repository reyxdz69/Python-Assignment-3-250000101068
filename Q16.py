# Assignment 3, Question 16
# Split a sentence into words

notice = input("Enter a one-line workshop notice: ")
words = notice.split()
for position, word in enumerate(words, start=1):
    print(position, word)
