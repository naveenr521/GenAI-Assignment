
# Task 1: Basic Class and Object Creation

class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print("Product Name:", self.name)
        print("Product Price:", self.price)
        print("Product Category:", self.category)

    def apply_discount(self, percent):
        discounted_price = self.price - (self.price * percent / 100)
        return discounted_price


# Creating two objects

product1 = Product("Laptop", 50000, "Electronics")
product2 = Product("Mobile", 20000, "Electronics")

# Displaying product information

print("Product 1 Details:")
product1.get_info()

print("\nProduct 2 Details:")
product2.get_info()

# Applying discount

print("\nDiscounted Price:")
print(product1.apply_discount(10))
