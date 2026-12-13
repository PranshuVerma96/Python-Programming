# 33. Collections: (a) compare a tuple and a set in terms of fixed values versus unique values (5); (b) decide
# whether a list or a dictionary suits storing names with marks better (5)

tupleItem = (1,2,3,"Pranshu","Sia","dia")
print(tupleItem)

# indexing 
print(tupleItem[3])
print(tupleItem[2])

# slicing 

print(tupleItem[0:])
print(tupleItem[0:5])
print(tupleItem[0::2])
print(tupleItem[::-1])

# one more thing tuple is immutable it can not be chang e

# tupleItem[0] = "Ria"
# print(tupleItem)
# it is a ordered collection here element is accessed using index

# if want to change 
list = list(tupleItem)

list[0]= "Manu"

convertedTule = tuple(list)
print(convertedTule)

# set is unordered collection here is the element are soted random order there is no indexing is allow for find the elemen t

# ever you declear set like this this treated as tuple than you have to under stood you are inilize the set using set function of currly brackes 

# mySet = (2,3,3)
# print(type(mySet))

# # you also can use like this it is treated as dict
# mySet = {}
# print(type(mySet))

# it is always store unique value 
mySet = {1,3,4,5, "Pranshu","Dia"}
print(mySet)
# that is not allowed
# print(mySet[0])

# another method to inlitize set 

mynewSet = set([1,2,3,4,44,5,5])
print(mynewSet)

# list is a ordered collection in python it is mutable 

myList = [10,30,40,"dia","mohan"]
print(myList)

# indexing 

print(myList[0])
print(myList[3])

#  slicing 

print(myList[0:])
print(myList[::-1])

# dictionary 
# empty diction 
# myDict = {}

# # you can create dict use dict function also
# myNewDict = dict()

myData = {
  "name " : "PRanshu",
  "Age": 39,
  "grade": 'A'
}

# you have to two ways to access the key of dictionary 

# ever you are use get function then if no value is exist on the dictionay than it will not rise any error it will give the none 
print(myData.get("name "))

# another mehtod to access the 
# if like this no value is exist than it will rise a error
print(myData["Age"])

# ever you want access all key of the  dictionary than use the key() method 

for key in myData.keys():
  print(key)
  
# ever you want to access all value of the dictionary than use the values fuctnion allso

for value in myData.values():
  print(value)
 
# ever you want to access all key and value than you have a function which name is items you can use this 

for key, value in myData.items():
  print("keys :" , key , " " "value : " , value) 
  
# you can update the particlar dict 
myData["name "] = "Dia"
print(myData)

