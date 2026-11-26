# Assignment 3, Question 37
# Find the second-largest distinct value

readings = [34.1, 36.5, 31.9, 36.5, 35.4]
distinct_readings = sorted(set(readings), reverse=True)
if len(distinct_readings) >= 2:
    print(f"Second-highest distinct reading: {distinct_readings[1]:.1f} C")
else:
    print("At least two different readings are required.")
