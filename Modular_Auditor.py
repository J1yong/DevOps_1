
def get_valid_input(inventory1, failed_attempt1):


    while True:
        quantity = input("Enter stock quantity (or 'quit' to exit): ")

        if quantity.lower() == "quit":
            generate_report(inventory1 , failed_attempt1)
            return "quit"

        if not quantity.isdigit():
            print("Error: Try agn!, Please enter a positive integer.")
            failed_attempt1 += 1
            continue 

        return int(quantity), failed_attempt1

def process_delivery(current_total, new_value):
    inventory = current_total + new_value
    return inventory

def calculate_tax(amount,tax):
    b = tax
    tax_amount = amount*b
    inventory = tax_amount + amount
    return inventory

def generate_report(total_units, failed_attempts):
    return print("You have quited, Total delivery Processed: ", total_units, "| Number of Failed/Rejected Entries: ", failed_attempts)


def main():

    inventory = 0
    tax_pay = 0.1
    new_inventory = 0
    failed_attempt = 0

    while True:
        quantity, failed_attempt = get_valid_input (inventory, failed_attempt)
        inventory = process_delivery(inventory, quantity)
        new_inventory = calculate_tax(inventory,tax_pay)
        print ("new quantity =", inventory, ",taxed quantity =", new_inventory)

        if inventory <= 500: 
            continue
         

        if inventory > 500:
            print("You have exceeded the limited!!!")
            return "quit"

main()
