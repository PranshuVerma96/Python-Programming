# # 35. Sets: (a) compare union, intersection and difference using two small sets (5); (b) show how a set
# removes duplicates from a collection and justify using it (5). [10]

# set is unordered collection in the python it is use store the unique value 
# here no indexing is allow

# there the two method the create a set 

# using set function 
mySet = set([1,2,3,4,4,89])
print(mySet)

# second is the useing carly bracket 

myNewSet = {1,2,3,4,5,5,5,6}
print(myNewSet)

# there are some operation to perform on the set 
# union in this operation it is combine the all element in the 

myData = myNewSet.union(mySet)
print(myData)

# intersection it will give the only commen element which is exist both set 

mynewData = mySet.intersection(myNewSet)
print(mynewData)

# difference give the only parent element which is not pressent in the child set

mysetValue = mySet.difference(myNewSet)
print(mysetValue)

# symentic difference it give the command element which is not in child 

myDataSet = mySet.symmetric_difference(myNewSet)
print(myDataSet)


