# Assignment 3, Question 4
# Reverse a string by walking its indices

code = input("Enter a label to reverse: ")
reversed_code = ""
for index in range(len(code) - 1, -1, -1):
    reversed_code += code[index]
print("Reversed label:", reversed_code)
