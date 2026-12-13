# #  Traversal: (a) compare looping over a string with looping over a dictionary using for (5); (b) explain
# when a while loop suits repeated input better than a for loop (5). [10]

# first we will discuss what is string you have to know that string is sequence of character clost in "", '', in python we to many operation to perfom on the string like first slcing and search some word.

# how inislize string 

str = "Pranshu"
print(str)

# in the string index is star from 0 
print(str[0])
print(str[1])

# we have to perform slicing operation on the string slicing mean find the some desired form from string using indexs

print(str[0:])
# if want reverse a string 
print(str[::-1])

# travsing using loop 
for word in str:
  print(word)
  
# On dictionary is a data type in python which is used to store the data in key value pair form 

myDict = {
  "name": "Dia",
  "Age": 34,
  "score":95
} 

print(myDict)

# loop over the dictinory 

for key,value in myDict.items():
  print("the key is : " , key , " ", "Value is : " , value)
  
  
  
# while loop is better than for loop for spectial conditon when repiton are nor given 
password = ""

while password != "1234":
    password = input("Enter password: ")

print("Access Granted")
  
