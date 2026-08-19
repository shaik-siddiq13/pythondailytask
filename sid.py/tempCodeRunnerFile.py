from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def make_payment(self,amount):
        pass 

class CreditCardPayment(Payment):
    def make_payment(self,amount):
        print(f"Paid {amount} using Credit Card")

class UpiPayment(Payment):
    def make_payment(self,amount):
        print(f"Paid {amount} via UPI")

# payment = Payment # Error : Can't instantiate abstract class
# payment.make_payment(1000)
credit = CreditCardPayment()
upi = UpiPayment()
credit.make_payment(1000)
upi.make_payment(500)