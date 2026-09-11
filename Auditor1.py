
inventory = 0
failed_entries = 0

while True:
    quantity = input("Enter stock quantity (or 'quit' to exit): ")


    if quantity.lower() == "quit":
        print("\n--- Inventory Report ---")
        print("Total Units Processed:", inventory)
        print("Number of Failed/Rejected Entries:", failed_entries)
        break

    if not quantity.isdigit():
        print("Error: Please enter a valid integer.")
        failed_entries += 1
        continue

    quantity = int(quantity)


    if quantity < 0:
        print("Error: Stock quantity cannot be negative.")
        failed_entries += 1
        continue



    inventory += quantity

    if inventory >= 500:
        print("Inventory limit reached. No more items can be added.")
        break
    
    print("Current inventory:", inventory)
