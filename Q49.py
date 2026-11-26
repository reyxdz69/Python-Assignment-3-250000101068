# Assignment 3, Question 49
# Show that a tuple is immutable and build a replacement

stops = ("Main Gate", "Library", "Workshop")
try:
    stops[1] = "Canteen"
except TypeError:
    print("Tuple elements cannot be reassigned.")

updated_stops = stops[:1] + ("Canteen",) + stops[2:]
print("Original:", stops)
print("Replacement:", updated_stops)
