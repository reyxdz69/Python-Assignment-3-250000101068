# Assignment 3, Question 26
# Display all ten list values

queue_counts = [12, 19, 18, 24, 20, 16, 15, 13, 11, 9]
for slot, total in enumerate(queue_counts, start=1):
    print(f"Pickup slot {slot:2}: {total:2} orders")
