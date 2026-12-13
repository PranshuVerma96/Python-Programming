# 0. Conditional statements: (a) write a program to test the basic leap-year conditions for a year (5); (b)
# write a program that places an age into child, teenager or adult (5). [10]

year = int(input("Enter the year : "))

if year%400==0 :
  print("Given year is leap year ", year)
elif year%4 == 0 and year %100!=0:
  print("Given year is leap year ", year)


else:
  print("Given year is not leap year : ", year)   
  
  
age = int(input("Enter your age: "))

if age < 13:
    print("Child")

elif age < 20:
    print("Teenager")

else:
    print("Adult")  
