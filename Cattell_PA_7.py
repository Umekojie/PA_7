"""Pizza toppings 7-4
Josephine Cattell
This program will be a loop that prompts the user to pizza toppings until they quit the loop
as they enter the toppings print they the topping is added to the pizza.
"""
pizza_toppings = []
active = True
while active:
    topping = input("Enter pizza topping, or enter 'quit' when done.")
    if not isinstance(topping, str):
        print ("Please use text only.")
        continue
    if topping.lower() == "quit":
        active = False
    else:
        print (f"Adding {topping} to your pizza.")
        pizza_toppings.append(topping)
print (f"Your pizza has {pizza_toppings} on it.")