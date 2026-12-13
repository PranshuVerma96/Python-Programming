# for loop print 1 to 10

# for i in range(1,11):
  # print(i)

# while loop 
from functools import reduce


i =1
while i < 5 :
  print(i)
  i += 1;
  
list2 = ['pranshu', 'rohit', 22, 45]
i = 0;
while i < len(list2):
  print(list2[i])
  i+=1 
  
# for each loop 

list1 = [23, 22, 45, 67, 12]

result = list(filter(lambda x: x > 30, list1))
print(result)

result2 = list(map(lambda x : x*30,list1))
print(result2)

numbers = [10,20,30,40]

for item in numbers:
  print(item)
  

# for each with dictionary 

myDict = {
  "name" : "Pranshu",
  "age" : 30,
  "Course" : "MCA"
} 

for key , value in myDict.items():
  print(key,value)


for key in myDict.keys():
  print(key)
  
for value in myDict.values():
  print(value)  
