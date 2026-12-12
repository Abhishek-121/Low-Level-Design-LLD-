from abc import ABC, abstractmethod
# This module demonstrates the Open/Closed Principle (OCP) by defining a PaymentMethod interface
# and its implementations.
class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount: int):
        pass

# Concrete implementations of the PaymentMethod interface.
# With this we can add new payment methods without modifying existing code.
class CreditCard(PaymentMethod):
    def pay(self, amount):
        print(f"Paying through CC of Rs. {amount}")

class Paypal(PaymentMethod):
    def pay(self, amount):
        print(f"Paying through Paypal of Rs. {amount}")

# PaymentProcessor handles the processing of payments using different payment methods.
class PaymentProcessor:
    def process_payment(self, pay_method: PaymentMethod, amount: int):
        pay_method.pay(amount)

cc = CreditCard()
paypal = Paypal()

pay_processor = PaymentProcessor()
pay_processor.process_payment(cc, 500)
pay_processor.process_payment(paypal, 1000)
