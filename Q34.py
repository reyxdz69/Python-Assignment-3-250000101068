# Assignment 3, Question 34
# Remove an element by index with pop()

names = ["east gate", "library", "canteen", "lab block"]
index = int(input("Which stop index should be removed (0 to 3)? "))

if 0 <= index < len(names):
    removed = names.pop(index)
    print("Removed stop:", removed)
    print("Remaining stops:", names)
else:
    print("Index is outside the displayed range.")
