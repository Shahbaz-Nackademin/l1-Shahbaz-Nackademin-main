# Inventory Management Exercise
# Create a program that manages a list of product dictionaries for a store inventory.
# Each product dictionary should contain the following keys: 'id', 'name', 'price', 'quantity', 'category'.
# Initialize the list with at least 10 sample products.
# Implement separate functions for each functionality.
# Handling errors is optional, try your best!
# """
# Show a menu for the user with the following options:

# 1. Display all products
# 2. Add a new product
# 3. Update a product's information
# 4. Remove a product
# 5. Search for a product by name
# 6. Calculate total inventory value
# 7. Find the most expensive product
# 8. Find products with low stock (quantity < 5)
# 9. Generate a report of products by category
# 10. Update quantities (simulate a sale)
# 11. Exit the program
# """

import random

# Sample categories
categories = ["Electronics", "Clothing", "Food", "Books", "Home"]

# Initialize inventory with sample products
inventory = [
    {"id": 1,"name": "Laptop","price": 999.99,"quantity": 10,"category": "Electronics",},
    {"id": 2,"name": "T-shirt","price": 19.99,"quantity": 50,"category": "Clothing",},
    {"id": 3, "name": "Apple", "price": 0.99, "quantity": 100, "category": "Food"},
    {"id": 4, "name": "Tv", "price": 799.99, "quantity": 50, "category": "Electronics"},
    {"id": 5, "name": "Book", "price": 15.99, "quantity": 20, "category": "Books"},
    {"id": 6, "name": "Gaming_Chair", "price": 299.99, "quantity": 5, "category": "Home"},
    {"id": 7, "name": "Headphones", "price": 89.99, "quantity": 50, "category": "Electronics"},
    {"id": 8, "name": "Jeans", "price": 39.99, "quantity": 30, "category": "Clothing"},
    {"id": 9, "name": "Pc", "price": 1199.99, "quantity": 10, "category": "Electronics"},
    {"id": 10, "name": "Desk Lamp", "price": 29.99, "quantity": 25, "category": "Home"},
    # Add more sample products here... 
]


def display_products():        # Displays all products in the inventory 
    for p in inventory:
        print(f"ID: {p['id']}, Name: {p['name']}, Price: {p['price']}, Quantity: {p['quantity']}, Category: {p['category']}")


def add_product():             # Adds a new product to the inventory
    try:
        new_id = len(inventory) + 1
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        qty = int(input("Enter product quantity: "))
        category = input("Enter category: ")
        inventory.append({"id": new_id, "name": name, "price": price, "quantity": qty, "category": category})
        print("Product added.")
    except ValueError:
        print("Invalid input.")


def update_product():        # Updates a product's information 
    try:
        pid = int(input("Enter product ID to update: "))
        for p in inventory:
            if p["id"] == pid:
                p["name"] = input(f"Enter new name (current: {p['name']}): ") or p["name"]
                p["price"] = float(input(f"Enter new price (current: {p['price']}): ") or p["price"])
                p["quantity"] = int(input(f"Enter new quantity (current: {p['quantity']}): ") or p["quantity"])
                p["category"] = input(f"Enter new category (current: {p['category']}): ") or p["category"]
                print("Product updated.")
                return
            
        print("Product ID not found.")
    except ValueError:
        print("Invalid input.")


def remove_product():       # Removes a product from the inventory
    try:
        pid = int(input("Enter product ID to remove: "))
        for p in inventory:
            if p["id"] == pid:
                inventory.remove(p)
                print("Product removed.")
                return
        print("Product not found.")
    except ValueError:
        print("Invalid input.")


def search_product():        # Searches for a product by name but is case insensitive
    # Implement searching for a product by name
    name = input("Enter product name to search: ").lower()
    for p in inventory:
        if name in p["name"].lower():
            print(p)



def calculate_total_value():        # Multply price * quantity for each product and sum them up
    # Implement calculating the total inventory value
    total = sum(p["price"] * p["quantity"] for p in inventory)
    print("Total inventory value:", total)


def find_most_expensive():       # Finds the product with the highest price 
    # Implement finding the most expensive product
    if inventory:
        expensive = max(inventory, key=lambda x: x["price"])
        print("Most expensive product:", expensive)
    else:
        print("Inventory empty.")


def find_low_stock():           # Finds products with quantity less than 5   <5
    # Implement finding products with low stock (quantity < 5)
    low = [p for p in inventory if p["quantity"] < 5]
    if low:
        for p in low: print(p)
    else:
        print("No low stock items.")


def generate_category_report():         # Group names by category 
    # Implement generating a report of products by category
    report = {}
    for p in inventory:
        report.setdefault(p["category"], []).append(p["name"])
    for cat, items in report.items():
        print(cat, ":", items)


def update_quantities():            # Simulate a sale by reducing quantity 
    # Implement updating quantities (simulate a sale)
    try:
        pid = int(input("Enter product ID to sell: "))
        qty = int(input("Enter quantity sold: "))
        for p in inventory:
            if p["id"] == pid:
                if p["quantity"] >= qty:
                    p["quantity"] -= qty
                    print("Sale complete. Remaining qty:", p["quantity"])
                else:
                    print("Not enough stock.")
                return
        print("Product not found.")
    except ValueError:
        print("Invalid input.")


# Main menu logic 
while True:               # Loop for the menu until user chooses to exit
    try:
        choice = int(input("""
    1. Display all products
    2. Add a new product
    3. Update a product's information
    4. Remove a product
    5. Search for a product by name
    6. Calculate total inventory value
    7. Find the most expensive product
    8. Find products with low stock
    9. Generate a report of products by category
    10. Update quantities (simulate a sale)
    11. Exit program
    Enter your choice: """).strip())         # Added .strip() to remove any extra spaces that could cause ValueError
    except ValueError:
        print("Please enter a valid number between 1 and 11.")
        continue

    if choice == 1:
        display_products()
    elif choice == 2:
        add_product()
    elif choice == 3:
        update_product()
    elif choice == 4:
        remove_product()
    elif choice == 5:
        search_product()
    elif choice == 6:
        calculate_total_value()
    elif choice == 7:
        find_most_expensive()
    elif choice == 8:
        find_low_stock()
    elif choice == 9:
        generate_category_report()
    elif choice == 10:
        update_quantities()
    elif choice == 11:
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a number between 1 and 11.")