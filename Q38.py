# Assignment 3, Question 38
# Remove duplicate entries and keep their order

scanned_tags = ["HC-08", "HC-09", "HC-08", "HC-11", "HC-09"]
unique_tags = []

for tag in scanned_tags:
    if tag not in unique_tags:
        unique_tags.append(tag)
print("First scan of each tag:", unique_tags)
