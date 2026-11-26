# Assignment 3, Question 40
# Find common list entries

morning_items = ["curd", "poha", "curd", "apples", "tea"]
evening_items = ["tea", "curd", "bread"]
common_items = []

for item in morning_items:
    if item in evening_items and item not in common_items:
        common_items.append(item)
print("Available in both slots:", common_items)
