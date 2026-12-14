# A 2 D numpy array is an array that contains rows and columns it is also called a matrix.

import numpy as np 

arr = np.array([
  [10,20,30],
  [40,50,60],
  [70,80,90]
])

print(arr)

# row Indeing is used to access a particular row from a 2-D array

print(arr[0])
print(arr[1])


# column indexing is used to access a particular column from a 2-D array.
print(arr[:,0])
print(arr[:,1])

# transposition means converting the rows of an array into columns and columns into rows.

print("Original Array")
print(arr)

print("Transpose : ")
print(arr.T)


