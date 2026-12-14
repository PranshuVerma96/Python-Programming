# Encapsulation means wrapping data and methodn together inside a single class and controllling access to that data.

class Bank:
  def __init__(self,balance):
    self.__balance = balance
    
  def deposite(self,amount):
    self.__balance += amount  
    
  def show_balance(self):
    print("Your balance is : ", self.__balance)
    

# creating a object 
b1 = Bank(5000)
b1.show_balance()
b1.deposite(3000)

b1.show_balance()
 
