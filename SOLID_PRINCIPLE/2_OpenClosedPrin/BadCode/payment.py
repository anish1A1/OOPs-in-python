
# The problem with this code is that whenever there is a new standard for payment we need to again modify the PaymentProcessor Code
# Open/Closed Principle states that a class should be open for extension but closed for modification.

class PaymentProcessor:
    def pay(self, payment_method:str, amount:int):
        
        if payment_method == "UPI":
            print(f"Starting UPI transaction of Rs. {amount}")
            print("UPI transaction finished")
        elif payment_method == "credit_card":
            print(f"Starting credit card transaction of Rs. {amount}")
            print("Credit card transaction finished")
        elif payment_method == "net_banking":
            print(f"Starting net banking transaction of Rs. {amount}")
            print("Net Banking transaction finished")
                
                
pay_p = PaymentProcessor()
pay_p.pay("UPI", 500)
# Now if our app aded google pay then we again need to modify the above class
# BAD CODE