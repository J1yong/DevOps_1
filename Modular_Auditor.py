def get_valid_input():
    while True:
        quantity = input("Enter stock quantity (or 'quit' to exit): ")

        if quantity.lower() == "quit":
            return "quit"

        if not quantity.isdigit():
            print("Error: Try agn!, Please enter a positive integer.")
            continue

        return int(quantity)

def process_delivery(current_total, new_value):
    inventory = current_total + new_value
    return inventory

def calculate_tax(amount,tax):
    b = tax
    tax_amount = amount*b
    inventory = tax_amount + amount
    return inventory




def main():

    inventory = 0
    tax_pay = 0.1

    while True:
        quantity = get_valid_input()
        inventory = process_delivery(inventory, quantity)
        new_inventory = calculate_tax(inventory,tax_pay)
        print ("new quantity =", inventory, ",taxed quantity =", new_inventory)

        if inventory > 500:
            print("You have exceeded the limited!!!")
            return "quit"

main()
