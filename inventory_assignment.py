import csv

inventory = []

# inventory csv
with open("inventory.csv", "r") as file:
    reader = csv.reader(file)
    
    for row in reader:
        if row[0] == "Item": 
            continue         
            
        inventory.append({
            "Item": row[0],
            "Quantity": int(row[1]),
            "Price": float(row[2])
        })

# program inventory menu
while True:

    print("\nINVENTORY MENU")
    print("1 - View Inventory")
    print("2 - Sell Item")
    print("3 - Exit")

    choice = input("Choose an option: ")

# view inventory
    if choice == "1":
        print("\nCurrent Inventory:")
        for item in inventory:
            print(item["Item"], "-", item["Quantity"], "units - $", item["Price"])

# sell item
    elif choice == "2":
        item_name = input("Enter item name to sell: ")
        found = False

        for item in inventory:
            if item["Item"].lower() == item_name.lower():
                found = True

                quantity_to_sell = int(input("Enter quantity to sell: "))

                if quantity_to_sell <= 0:
                    print("Quantity must be greater than 0.")

                elif quantity_to_sell > item["Quantity"]:
                    print("Not enough stock. Cannot go negative.")

                else:
                    item["Quantity"] = item["Quantity"] - quantity_to_sell
                    print("Item sold successfully.")

                break

        if not found:
            print("Item does not exist in inventory.")

# exit program
    elif choice == "3":
        break

    else:
        print("Invalid option.")

# updated inventory
with open("inventory.csv", "w") as file:
    writer = csv.writer(file)

    # write header
    writer.writerow(["Item", "Quantity", "Price"])

    # write rows
    for item in inventory:
        writer.writerow([item["Item"], item["Quantity"], item["Price"]])

print("Inventory saved. Program ended.")