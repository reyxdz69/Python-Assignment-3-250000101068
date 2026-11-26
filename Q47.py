# Assignment 3, Question 47
# Count a tuple entry with count()

modes = ("idle", "reading", "reading", "offline", "reading")
target = input("Enter a sensor mode: ").strip().lower()
print(f"{target!r} appears {modes.count(target)} times.")
