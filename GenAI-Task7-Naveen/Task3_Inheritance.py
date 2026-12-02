
# Task 3: Single-Level Inheritance

class Product:

    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print("Product Name:", self.name)
        print("Product Price:", self.price)
        print("Product Category:", self.category)


# Child class

class ElectronicProduct(Product):

    def __init__(self, name, price, category, warranty_years):

        super().__init__(name, price, category)

        self.warranty_years = warranty_years

    # Method overriding

    def get_info(self):
        print("Product Name:", self.name)
        print("Product Price:", self.price)
        print("Product Category:", self.category)
        print("Warranty:", self.warranty_years, "years")


# Creating an object

product1 = ElectronicProduct(
    "Laptop",
    50000,
    "Electronics",
    2
)

# Calling the overridden method

product1.get_info()
