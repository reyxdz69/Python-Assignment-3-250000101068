# Assignment 3, Question 43
# Find the index of a list entry

route = ["east gate", "library", "canteen", "hostel"]
target = input("Enter a stop name: ").strip().lower()
if target in route:
    print("Index of the stop:", route.index(target))
else:
    print("Stop is absent from this route.")
