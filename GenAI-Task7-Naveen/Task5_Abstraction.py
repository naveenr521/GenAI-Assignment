
# Task 5: Abstraction

from abc import ABC, abstractmethod


# Abstract class

class Payment(ABC):

    @abstractmethod
    def process_payment(self, amount):
        pass


# Credit Card Payment class

class CreditCardPayment(Payment):

    def process_payment(self, amount):
        print("Processing Credit Card Payment")
        print("Payment Amount:", amount)
        print("Credit Card Payment Successful")


# UPI Payment class

class UPIPayment(Payment):

    def process_payment(self, amount):
        print("Processing UPI Payment")
        print("Payment Amount:", amount)
        print("UPI Payment Successful")


# Creating objects

payment1 = CreditCardPayment()
payment2 = UPIPayment()

# Calling methods

payment1.process_payment(5000)

print()

payment2.process_payment(2000)
