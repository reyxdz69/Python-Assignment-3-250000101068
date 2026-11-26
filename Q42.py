# Assignment 3, Question 42
# Count a matching list entry

statuses = ["packed", "ready", "packed", "cancelled", "ready", "ready"]
target = input("Status to count (packed/ready/cancelled): ").strip().lower()
print(f"{target!r} appears {statuses.count(target)} times.")
