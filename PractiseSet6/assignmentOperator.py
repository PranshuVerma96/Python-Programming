# 28. Assignment and comparison operators: (a) change a numeric variable using compound assignment
# operators (5); (b) take two numbers from the user and print the larger one (5). [10]

listItem = [10,20,30,40,50]

sum = 0;

for i in listItem:
  sum +=i
print("the sum is  : ", sum)  

# take two number from use 

num1 = float(input("Enter the first number : "))
num2 = float(input("Enter the second number: "))

if num1 > num2:
  print("Greater number is : " , num1)

elif num2 > num1:
  print("Greater number is : ", num2)

else:
  print("Both are same ")
