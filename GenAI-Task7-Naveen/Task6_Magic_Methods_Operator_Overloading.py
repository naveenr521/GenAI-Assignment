
# Task 6: Magic Methods and Operator Overloading

class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    # Magic method for readable string representation

    def __str__(self):
        return f"Product({self.name}, {self.price}, {self.category})"

    # Operator overloading

    def __add__(self, other):
        return self.price + other.price


# Creating two objects

product1 = Product("Laptop", 50000, "Electronics")
product2 = Product("Mobile", 20000, "Electronics")

# Calling __str__ using print()

print("Product 1:", product1)
print("Product 2:", product2)

# Adding two Product objects

total_price = product1 + product2

print("\nCombined Product Price:", total_price)
