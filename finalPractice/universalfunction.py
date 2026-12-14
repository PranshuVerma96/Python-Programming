# in numpy universal funtion are use to perform the mathematical operation on the array 

import numpy as np 

arr = np.array([9,2,3,4])

# first universal function is sqrl

print(np.square(arr))
# print(np.factorial(arr))


arr2 = np.array([3,45,66,7])
print(np.maximum(arr,arr2))
print(np.minimum(arr,arr2))
print(np.add(arr,arr2))

arr3 = np.array([-1,2,-3,-5,3])
print(np.abs(arr3))

print(np.square(arr3))
# print(np.sqrt(arr3))
