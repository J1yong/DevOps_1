
inventory = 0

while True:
    quantity = input("Enter stock quantity (or 'quit' to exit): ")


    if quantity.lower() == "quit":
        break

    if not quantity.isdigit():
        print("Error: Please enter a valid integer.")
        continue

    quantity = int(quantity)


    if quantity < 0:
        print("Error: Stock quantity cannot be negative.")
        continue



    inventory += quantity

    if inventory >= 500:
        print("Inventory limit reached. No more items can be added.")
        break
    
    print("Current inventory:", inventory)