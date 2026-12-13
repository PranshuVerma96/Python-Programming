# 6. Input-based calculation: (a) write a program that computes the gross amount from quantity and price
# (5); (b) add a simple discount condition and print the amount payable (5). [10]


quantity = int(input("Enter the quantity : "))
amount = float(input("Enter the amout: "))

grossAmout = quantity * amount


# discount available up to 500 

if grossAmout > 1500:
  discount = grossAmout *10/100
else:
  discount = 0
  
payable_amount = grossAmout - discount

print("Payable amount : ", payable_amount)
print("Discount " , discount)
print("Gross amount : " , grossAmout)
    

