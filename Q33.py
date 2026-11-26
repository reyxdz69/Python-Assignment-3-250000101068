# Assignment 3, Question 33
# Remove an element by value

basket = ["poha", "curd", "bananas", "roasted chana"]
item = input("Item to remove from the basket: ").strip().lower()
if item in basket:
    basket.remove(item)
    print("Updated basket:", basket)
else:
    print("Item was absent.")
