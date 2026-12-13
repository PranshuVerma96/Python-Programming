# 9. Logical conditions: (a) write a program to test whether a number falls in a given range (5); (b) write a
# program to test whether a number is divisible by both 2 and 3 (5). [10]




number = int(input("Enter your number : "))

# for i in range(1,100):
#   if i == number:
#     print("The number the given range")
#     break
# else:
#     print("number is out of range")  

if number >1 and number<=100:
  print("The number is the given range " , number)
else:
  print("the number is not in given range " , number)   
    
if (number%2 == 0 and number %3 == 0):
  print("Number is divisible by both " , number)    
elif(number%2 ==0):
  print("Number is only divisible by 2 ", number)

elif(number%3 ==0):
  print("The number is divisible by only 3:  " ,number )  
  
else:
  print("Number is not divisble by 3 and 2 also ", number)    
