# Assignment 3, Question 32
# Append five elements to an existing list

crate_codes = ["HC-101", "HC-102"]
new_codes = ["HC-103", "HC-104", "HC-105", "HC-106", "HC-107"]

for code in new_codes:
    crate_codes.append(code)

print("Combined crate register:", crate_codes)
