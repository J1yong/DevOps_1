
inventory = 0

#get_valid_input(): Handles the prompt, handles input validation, and
#returns a valid integer or a "quit" signal.

def get_valid_input():
    while True:
        quantity = input("Enter stock quantity (or 'quit' to exit): ")

        if quantity.lower() == "quit":
            return "quit"

        if not quantity.isdigit():
            print("Error: Please enter a valid integer and it cant be negative.")
            continue

    return 
      
get_valid_input()