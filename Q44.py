# Assignment 3, Question 44
# Compare copying a list with assigning an alias

inspection_queue = ["HC-041", "HC-046"]
same_queue = inspection_queue
queue_at_opening = inspection_queue.copy()

same_queue.append("HC-050")
print("Original queue:", inspection_queue)
print("Alias:", same_queue)
print("Snapshot made with copy():", queue_at_opening)
