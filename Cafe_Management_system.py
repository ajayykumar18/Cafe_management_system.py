import datetime

# Menu Items and Prices
menu = {
    "Mocha": 150,
    "Tea": 100,
    "Green Tea": 120,
    "Cold Coffee": 130,
    "Latte": 140,
    "Cappuccino": 160,
    "Espresso": 170
}

# Size Options (Volume)
sizes = {
    "Small": 240,
    "Medium": 320,
    "Large": 360
}

# Add-ons
addons = {
    "Biscuit": 20,
    "Cookies": 30,
    "None": 0
}


def show_menu():
    print("\n" + "=" * 50)
    print("           PRIYA'S CAFE MENU")
    print("=" * 50)

    print("\nCoffee Menu:")
    for item, price in menu.items():
        print(f"{item:<15} Rs {price}")

    print("\nSizes:")
    for size, volume in sizes.items():
        print(f"{size:<10} {volume} ml")

    print("\nAdd-ons:")
    for addon, price in addons.items():
        print(f"{addon:<10} Rs {price}")

    print("=" * 50)


def take_order():

    orders = []

    while True:

        item = input("\nEnter Item Name (or 'done' to finish): ").title()

        if item == "Done":
            break

        if item not in menu:
            print("❌ Sorry! Item not available.")
            continue

        print(f"\n✅ {item} is available")
        print(f"Price: Rs {menu[item]}")

        size = input("Choose Size (Small/Medium/Large): ").title()

        if size not in sizes:
            print("❌ Invalid Size")
            continue

        try:
            quantity = int(input("Enter Quantity: "))

            if quantity <= 0:
                print("❌ Quantity must be greater than 0")
                continue

        except ValueError:
            print("❌ Enter a valid quantity")
            continue

        addon = input(
            "Choose Add-on (Biscuit/Cookies/None): ").title()

        if addon not in addons:
            addon = "None"

        item_total = (menu[item] + addons[addon]) * quantity

        print("\n----- ITEM BILL -----")
        print(f"Item      : {item}")
        print(f"Size      : {size}")
        print(f"Quantity  : {quantity}")
        print(f"Add-on    : {addon}")
        print(f"Amount    : Rs {item_total}")
        print("---------------------")

        orders.append({
            "item": item,
            "size": size,
            "quantity": quantity,
            "addon": addon
        })

    return orders


def generate_bill(orders):

    subtotal = 0

    print("\n")
    print("=" * 60)
    print("                 PRIYA'S CAFE BILL")
    print("=" * 60)

    current_time = datetime.datetime.now()

    print("Date & Time:",
          current_time.strftime("%d-%m-%Y %H:%M:%S"))

    print("-" * 60)

    print(
        f"{'Item':<15}{'Qty':<8}{'Addon':<12}{'Amount'}"
    )

    print("-" * 60)

    for order in orders:

        item = order["item"]
        quantity = order["quantity"]
        addon = order["addon"]

        amount = (
            menu[item] + addons[addon]
        ) * quantity

        subtotal += amount

        print(
            f"{item:<15}{quantity:<8}"
            f"{addon:<12}Rs {amount}"
        )

    discount = 0

    if subtotal > 700:
        discount = subtotal * 0.15

    final_amount = subtotal - discount

    print("-" * 60)

    print(f"Subtotal          : Rs {subtotal:.2f}")
    print(f"Discount (15%)    : Rs {discount:.2f}")
    print(f"Final Amount      : Rs {final_amount:.2f}")

    print("=" * 60)
    print("          THANK YOU FOR VISITING!")
    print("=" * 60)


def main():

    while True:

        print("\n")
        print("=" * 40)
        print("      PRIYA'S CAFE SYSTEM")
        print("=" * 40)

        print("1. Show Menu")
        print("2. Place Order")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_menu()

        elif choice == "2":

            show_menu()

            orders = take_order()

            if len(orders) == 0:
                print("\nNo items ordered.")
            else:
                generate_bill(orders)

        elif choice == "3":
            print("\nThank You! Visit Again.")
            break

        else:
            print("❌ Invalid Choice. Please try again.")


main()
