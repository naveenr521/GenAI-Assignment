
# Task 7: Simple Inventory Management System

# Product class

class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print("Product Name:", self.name)
        print("Product Price:", self.price)
        print("Product Category:", self.category)

    # Operator overloading

    def __add__(self, other):
        return self.price + other.price


# Inventory class

class Inventory:

    def __init__(self):
        self.products = []

    # Adding a product

    def add_product(self, product):
        self.products.append(product)
        print(product.name, "added successfully.")

    # Removing a product

    def remove_product(self, name):

        for product in self.products:

            if product.name.lower() == name.lower():
                self.products.remove(product)
                print(name, "removed successfully.")
                return

        print("Product not found.")

    # Calculating total inventory value

    def get_total_value(self):

        total = 0

        for product in self.products:
            total += product.price

        return total

    # Displaying all products

    def show_all_products(self):

        if len(self.products) == 0:
            print("Inventory is empty.")

        else:

            for product in self.products:
                print("--------------------")
                product.get_info()


# Store class

class Store:

    def __init__(self, store_name):
        self.store_name = store_name
        self.inventory = Inventory()

    # Taking input and creating Product object

    def add_new_product(self):

        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        category = input("Enter product category: ")

        product = Product(name, price, category)

        self.inventory.add_product(product)

    # Displaying store summary

    def show_summary(self):

        total_items = len(self.inventory.products)
        total_value = self.inventory.get_total_value()

        print("\n========== STORE SUMMARY ==========")
        print("Store Name:", self.store_name)
        print("Total Products:", total_items)
        print("Total Inventory Value:", total_value)
        print("===================================")


# Creating a Store object

store = Store("Naveen Electronics")


# Adding three products

print("Enter Product 1 Details")
store.add_new_product()

print("\nEnter Product 2 Details")
store.add_new_product()

print("\nEnter Product 3 Details")
store.add_new_product()


# Displaying all products

print("\n========== ALL PRODUCTS ==========")
store.inventory.show_all_products()


# Displaying summary

store.show_summary()


# Removing a product

print("\nRemoving a Product")
store.inventory.remove_product("Mobile")


# Displaying updated summary

store.show_summary()


# Testing operator overloading

if len(store.inventory.products) >= 2:

    product1 = store.inventory.products[0]
    product2 = store.inventory.products[1]

    print("\nCombined Price of Two Products:")
    print(product1 + product2)
