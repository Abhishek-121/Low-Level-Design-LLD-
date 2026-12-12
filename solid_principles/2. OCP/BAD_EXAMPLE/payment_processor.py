# This file contains an example of bad code for the Open/Closed Principle (OCP)
# It violates OCP because adding a new payment type requires modifying the existing code

class PaymentProcessor:
    def pay(self, payment_type, amount):
        if payment_type == "credit_card":
            print(f"Processing credit card payment of {amount}")
        elif payment_type == "paypal":
            print(f"Processing PayPal payment of {amount}")
        else:
            print(f"Payment type {payment_type} not supported")

pay_type = PaymentProcessor()
pay_type.pay("credit_card", 100)
