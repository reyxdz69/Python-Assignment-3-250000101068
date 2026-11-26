# Assignment 3, Question 25
# Check equality without regard to case

registered = input("Registered station name: ")
scanned = input("Scanned station name: ")
print("Names match ignoring case:", registered.casefold() == scanned.casefold())
