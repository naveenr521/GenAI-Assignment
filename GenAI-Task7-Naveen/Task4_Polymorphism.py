
# Task 4: Polymorphism

class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print("Product Information")


# Laptop class

class Laptop(Product):

    def get_info(self):
        print("\nLaptop Details:")
        print("Name:", self.name)
        print("Price:", self.price)
        print("Category:", self.category)
        print("Type: Portable Computer")


# Mobile class

class Mobile(Product):

    def get_info(self):
        print("\nMobile Details:")
        print("Name:", self.name)
        print("Price:", self.price)
        print("Category:", self.category)
        print("Type: Smartphone")


# Creating objects

product1 = Laptop("HP Laptop", 50000, "Electronics")
product2 = Mobile("Samsung Mobile", 20000, "Electronics")

# Storing objects in a list

products = [product1, product2]

# Calling the same method on different objects

for product in products:
    product.get_info()
