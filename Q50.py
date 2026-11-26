# Assignment 3, Question 50
# Set operations on station groups

morning_stations = {"Gate", "Library", "Workshop"}
evening_stations = {"Library", "Canteen", "Workshop"}

print("Any shift:", sorted(morning_stations | evening_stations))
print("Both shifts:", sorted(morning_stations & evening_stations))
print("Morning only:", sorted(morning_stations - evening_stations))
print("Exactly one shift:", sorted(morning_stations ^ evening_stations))
