
# Task 2: Constructor and Encapsulation

class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.__price = price
        self.category = category

    # Getter method
    def get_price(self):
        return self.__price

    # Setter method
    def set_price(self, new_price):

        if new_price > 0:
            self.__price = new_price
            print("Price updated successfully.")
        else:
            print("Price must be greater than zero.")

    def get_info(self):
        print("Product Name:", self.name)
        print("Product Price:", self.__price)
        print("Product Category:", self.category)


# Creating an object

product1 = Product("Laptop", 50000, "Electronics")

# Displaying original price

print("Original Price:", product1.get_price())

# Updating price using setter

product1.set_price(55000)

# Displaying updated price

print("Updated Price:", product1.get_price())

# Testing invalid price

product1.set_price(-100)

# Displaying product information

product1.get_info()
