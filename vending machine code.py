# ==============================
# Vending Machine Application
# Author: ..........................
# Description: Console-based vending machine program
# ==============================

# Dictionary containing vending machine items
items = {
    "A1": {"name": "Coca-Cola", "price": 1.50},
    "A2": {"name": "Water", "price": 1.00},
    "B1": {"name": "Chips", "price": 1.25},
    "B2": {"name": "Chocolate Bar", "price": 1.75}
}

def display_menu():
    """Display available items"""
    print("\n====== VENDING MACHINE MENU ======")
    for code, item in items.items():
        print(f"{code}: {item['name']} - ${item['price']:.2f}")
    print("==================================")

def get_user_selection():
    """Get and validate user selection"""
    while True:
        choice = input("Enter the item code: ").upper()
        if choice in items:
            return choice
        else:
            print("Invalid code. Please try again.")

def process_payment(price):
    """Handle payment and calculate change"""
    total_paid = 0.0
    while total_paid < price:
        try:
            money = float(input(f"Insert money (${price - total_paid:.2f} remaining): "))
            if money > 0:
                total_paid += money
            else:
                print("Please insert a valid amount.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    return total_paid - price

def dispense_item(item_code, change):
    """Dispense item and show change"""
    item = items[item_code]
    print(f"\nDispensing {item['name']}...")
    print(f"Your change is: ${change:.2f}")
    print("Thank you for using the vending machine!")

def main():
    """Main program"""
    print("Welcome to the Vending Machine!")
    display_menu()
    selection = get_user_selection()
    price = items[selection]['price']
    print(f"You selected {items[selection]['name']} costing ${price:.2f}")
    change = process_payment(price)
    dispense_item(selection, change)

if __name__ == "__main__":
    main()