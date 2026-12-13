# 6. What is a user-defined function? List the key parts needed to define and to call one. [7]

def sum(number1, number2):
  result = number1 + number2;
  return result;


def division(number1 , number2):
  if number2 == 0:
    return "Not possible"
  else:
    return number1 / number2


# not return 

def multiply(number1, number2):
  print("Answer is " , number1 * number2)
  
  
number1 = int(input("Enter the first number : "));
number2 = int(input("Enter the second number : "));

data1 = sum(number1,number2)
print("Answer is : " , data1);

data2 = division(number1, number2)
print("Answer is : " , data2)

multiply(number1, number2)
