from dataclasses import field
from enum  import Enum 

from abc import ABC, abstractmethod


class PaymentError(Exception):
    pass 

class PaymentMethod(ABC): 
   
    @abstractmethod
    def processPayment(self, amount):
        pass 
    
    @abstractmethod
    def validate(self, amount):
        pass 


class CreditCard(PaymentMethod): 
    def __init__(self, card_num):
        self.card_num = card_num 
    
    @property
    def get_balance(self): 
        balance = 100
        return balance
    
    def processPayment(self, amount):
        if self.validate(amount):
            print("Processing payment using credit Card")
        else: 
            raise PaymentError("Crdit card not validated")

    def validate(self, amount): 
        if self.get_balance >= amount: 
            return True
        else:
            return False

class PayPal(PaymentMethod): 
    def __init__(self, paypal_id):
        self.paypal_id = paypal_id 
        pass 

    @property
    def get_balance(self): 
        balance = 100
        return balance
    
    def processPayment(self, amount):
        if self.validate(amount):
            print("Processing payment using Paypal")
        else: 
            raise PaymentError("paypal not valid")

    def validate(self, amount): 
        if self.get_balance >= amount: 
            return True
        else:
            return False

    
class BankTransfer(PaymentMethod): 
    def __init__(self, bank_acc_num):
        self.bank_acc_num = bank_acc_num 
         

    @property
    def get_balance(self): 
        balance = 100
        return balance
    
    def processPayment(self, amount):
        if self.validate(amount):
            print("Processing payment using Bank Transfer")
        else: 
            raise PaymentError("Bank Transfer not valid")

    def validate(self, amount): 
        if self.get_balance >= amount: 
            return True
        else:
            return False

class CheckoutService(): 
    def __init__(self, payment_method:PaymentMethod):
        self.payment_method = payment_method

    def checkout(self, amount):
        self.payment_method.processPayment(amount)


def main(paymentType, args):
    
    payment_registery = {
        "CREDIT_CARD" : CreditCard,
        "PAYPAL": PayPal,
        "BANK_TRANSFER": BankTransfer,
    }

    payment_class = payment_registery[paymentType]
    payment_instance = payment_class(args)
    checkOut = CheckoutService(payment_instance)
    checkOut.checkout(50)

    # cc = CreditCard("12321444")
    # checkOut = CheckoutService(cc)
    # checkOut.checkout(50)

    # pp = PayPal("jcd@hhh.com")
    # checkOut = CheckoutService(pp)
    # checkOut.checkout(50)

    # bt = BankTransfer("jjdh2337292")
    # checkOut = CheckoutService(bt)
    # checkOut.checkout(50)


if __name__ == "__main__":
    main("CREDIT_CARD", "12343543")
    main("PAYPAL", "user@example.com")
    main("BANK_TRANSFER", "ACC123456")