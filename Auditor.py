inventory = 0
failed_entries = 0

while inventory < 500:

    input_value = input("Enter the number of items to add to inventory: ")

    if input_value.lower() == "quit":
            print("Total Units Processed:", inventory)
            print("Number of Failed/Rejected Entries:", failed_entries)
            break

    if not input_value.isdigit():
        print("Error: Please enter a valid number.")
        failed_entries += 1
        continue

    if int(input_value) < 0:
        print("Error: Please enter a positive number.")
        failed_entries += 1
        continue


    inventory = inventory + int(input_value)
    

    if inventory >= 500:
        print("Current inventory:", inventory)
        if inventory >= 500:
            print("Inventory limit reached. No more items can be added.")
            break

