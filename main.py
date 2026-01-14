account_balance = 0
warehouse = {}
operations_history = []

print("Welcome to the Company Account and Warehouse Management System!")
print("=" * 60)

while True:

    print("\nAvailable commands:")
    print("- balance")
    print("- sale")
    print("- purchase")
    print("- account")
    print("- list")
    print("- warehouse")
    print("- review")
    print("- end")

    command = input("\nEnter command: ").lower()

    if command == "balance":
        try:
            amount = float(input("Enter amount to add (positive) or subtract (negative): "))
            account_balance += amount
            operations_history.append(f"BALANCE: {amount:+.2f}, New balance: {account_balance:.2f}")
            print(f"Balance updated! Current balance: {account_balance:.2f}")
        except ValueError:
            print("ERROR: Please enter a valid number!")


    elif command == "sale":
        product_name = input("Enter product name: ")

        try:
            price = float(input("Enter product price: "))
            quantity = int(input("Enter quantity sold: "))

            if price <= 0 or quantity <= 0:
                print("ERROR: Price and quantity must be positive!")
                continue

            total_sale = price * quantity

            account_balance += total_sale

            if product_name in warehouse:
                warehouse[product_name]['quantity'] -= quantity

                if warehouse[product_name]['quantity'] <= 0:
                    del warehouse[product_name]
            else:
                pass

            operations_history.append(
                f"SALE: {product_name}, Price: {price:.2f}, Quantity: {quantity}, Total: {total_sale:.2f}")
            print(f"Sale recorded! Total: {total_sale:.2f}, New balance: {account_balance:.2f}")

        except ValueError:
            print("ERROR: Please enter valid numbers for price and quantity!")


    elif command == "purchase":
        product_name = input("Enter product name: ")

        try:
            price = float(input("Enter product price: "))
            quantity = int(input("Enter quantity to purchase: "))

            if price <= 0 or quantity <= 0:
                print("ERROR: Price and quantity must be positive!")
                continue

            total_cost = price * quantity

            if account_balance - total_cost < 0:
                print(
                    f"ERROR: Insufficient funds! Purchase cost: {total_cost:.2f}, Current balance: {account_balance:.2f}")
                continue

            account_balance -= total_cost

            if product_name in warehouse:

                warehouse[product_name]['quantity'] += quantity
                warehouse[product_name]['price'] = price  # Update to latest price
            else:

                warehouse[product_name] = {'price': price, 'quantity': quantity}

            operations_history.append(
                f"PURCHASE: {product_name}, Price: {price:.2f}, Quantity: {quantity}, Total: {total_cost:.2f}")
            print(f"Purchase recorded! Total cost: {total_cost:.2f}, New balance: {account_balance:.2f}")

        except ValueError:
            print("ERROR: Please enter valid numbers for price and quantity!")


    elif command == "account":
        print(f"\nCurrent account balance: {account_balance:.2f}")


    elif command == "list":
        print("\n" + "=" * 60)
        print("WAREHOUSE INVENTORY")
        print("=" * 60)

        if len(warehouse) == 0:
            print("Warehouse is empty!")
        else:
            for product_name, details in warehouse.items():
                print(f"Product: {product_name}")
                print(f"  Price: {details['price']:.2f}")
                print(f"  Quantity: {details['quantity']}")
                print(f"  Total value: {details['price'] * details['quantity']:.2f}")
                print("-" * 60)


    elif command == "warehouse":
        product_name = input("Enter product name to check: ")

        if product_name in warehouse:
            print(f"\nProduct: {product_name}")
            print(f"  Price: {warehouse[product_name]['price']:.2f}")
            print(f"  Quantity: {warehouse[product_name]['quantity']}")
            print(f"  Total value: {warehouse[product_name]['price'] * warehouse[product_name]['quantity']:.2f}")
        else:
            print(f"Product '{product_name}' not found in warehouse!")


    elif command == "review":
        from_input = input("Enter 'from' index (or press Enter for beginning): ")
        to_input = input("Enter 'to' index (or press Enter for end): ")

        if from_input == "" and to_input == "":

            from_index = 0
            to_index = len(operations_history)
        else:
            try:

                from_index = 0 if from_input == "" else int(from_input)
                to_index = len(operations_history) if to_input == "" else int(to_input)

                if from_index < 0 or to_index < 0:
                    print("ERROR: Indices cannot be negative!")
                    continue

                if from_index > len(operations_history) or to_index > len(operations_history):
                    print(f"ERROR: Indices out of range! Valid range: 0 to {len(operations_history)}")
                    continue

                if from_index > to_index:
                    print("ERROR: 'from' index cannot be greater than 'to' index!")
                    continue

            except ValueError:
                print("ERROR: Please enter valid numbers for indices!")
                continue

        print("\n" + "=" * 60)
        print("OPERATIONS HISTORY")
        print("=" * 60)

        if len(operations_history) == 0:
            print("No operations recorded yet!")
        elif from_index >= len(operations_history):
            print("No operations in this range!")
        else:
            for i in range(from_index, min(to_index, len(operations_history))):
                print(f"[{i}] {operations_history[i]}")


    elif command == "end":
        print("\nThank you for using the Company Account and Warehouse Management System!")
        print("Goodbye!")
        break


    else:
        print(f"ERROR: '{command}' is not a valid command. Please try again.")


# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
