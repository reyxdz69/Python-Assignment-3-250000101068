# Assignment 3, Question 31
# Insert an element at a specified position

route = ["Hostel Gate", "Library", "Main Gate"]
stop = input("Extra stop name: ").strip()
position = int(input(f"Insert at position (1 to {len(route) + 1}): "))

if 1 <= position <= len(route) + 1:
    route.insert(position - 1, stop)
    print("Updated route:", route)
else:
    print("Position is outside the route.")
