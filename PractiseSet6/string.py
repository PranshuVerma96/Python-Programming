# 5. Enumerate the basic string operations in Python, and explain what indexing and slicing are used for. [7

# string is a squence of character enclosed in double codes and single ' ' also 
str = "pranshu  is a Bad Boy"
print(str)

# string operation 
firstName = "Pranshu"
lastName = "Verma"

result = firstName + lastName
print(result)



# find the lenght of string 
print(firstName.lower())
print(lastName.upper())
print(len(str))

# in string in python indexing is start from 0 

print(str[0]);
print(str[4])

# slicing 


print(str[0:])
print(str[1:4])
print(str[::])
print(str[::-1])
print(str[0::2])


# membership 

if 'p' in str:
  print("ha")
  
  
# count vowel

# string = 'PRanshu'


string = input("Enter your string : ")
vowel = 0
consonent = 0
for i in string:
  if i in 'aeoui':
    vowel += 1
  else:
    consonent +=1
   
print("Vowel is " , vowel)
print("Consonent is : ", consonent)
