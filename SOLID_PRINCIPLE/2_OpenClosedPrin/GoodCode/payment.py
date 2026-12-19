from abc import ABC, abstractmethod

class PaymentMethod(ABC):

    @abstractmethod
    def pay(self, amount:int):
        pass
    

class UPIPay(PaymentMethod):
    def pay(self, amount:int):
        print(f"Starting UPI transaction of Rs. {amount}")
        print("UPI transaction finished")
        
class CreditCard(PaymentMethod):
    def pay(self, amount:int):
        print(f"Starting credit card transaction of Rs. {amount}")
        print("Credit Card transaction finished")
 
class NetBanking(PaymentMethod):
    def pay(self, amount:int):
        print(f"Starting net banking transaction of Rs. {amount}")
        print("Net Banking transaction finished")

# We do not change the main class to pay as written in here.
class PaymentProcessor:
    def processPayment(self, payment_method:PaymentMethod, amount:int):
        payment_method.pay(amount)

credit = CreditCard()
net_banking = NetBanking()
upi = UPIPay()


payment_process = PaymentProcessor()
payment_process.processPayment(credit, 2000)

payment_process.processPayment(upi, 400)
payment_process.processPayment(net_banking, 5000)