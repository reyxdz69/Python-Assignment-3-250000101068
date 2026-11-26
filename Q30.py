# Assignment 3, Question 30
# Count even and odd integers in a list

lockers = [18, 31, 42, 53, 68, 70, 77]
even = 0
odd = 0
for locker in lockers:
    if locker % 2 == 0:
        even += 1
    else:
        odd += 1
print("Even-numbered lockers:", even)
print("Odd-numbered lockers:", odd)
