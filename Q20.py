# Assignment 3, Question 20
# Format a simulated grocery receipt two ways

product = "Roasted chana"
quantity = 3
unit_price = 42.5
total = quantity * unit_price

print("{} x {} = Rs. {:.2f}".format(quantity, product, total))
print(f"{quantity} x {product} = Rs. {total:.2f}")
