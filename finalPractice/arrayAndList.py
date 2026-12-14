#  NumPy array basics: (a) distinguish a Python list from a NumPy array for numeric data (5); (b) discuss
# creating arrays, scalar operations and indexing (5); (c) write a short NumPy program that creates an
# array, adds a scalar and prints selected elements (6).

# in python numpy is a third parity library which is used to perfroming mathematical operaion on the array element 

# list is a ordered collection in python which store the different type of value in place 

# creating a array 
import numpy as np 

arr = np.array([2,3,4,5])
# if here you are perform any scalor operation it will reflected the all element in the array 

print(arr + 8)
print(arr * 3)


# creating a list 
myList = [1,3,"Dia",4.3]
print(myList)

# ever here you are perform any scalor operation 
print(myList * 3)


# discuss creating array sclaar operaion s and indexing 

# in array scalor operation are peron on the single value on the all element in the array 

arr2 = np.array([3,2,4,5])
print(arr2*3)
print(arr2+5)

# array indexing in array are used to access the random element from the array 

print(arr2[2])
print(arr2[3])

# write a short numpy program that creates an array, adds a scaar and pring the selected elements 

arr3 = np.array([4,5,6,7])

# scalor operation 
print(arr+3)
print(arr*3)

# print the selected element 

print("First element is " , arr3[0])
print("Last element is " , arr3[3])
