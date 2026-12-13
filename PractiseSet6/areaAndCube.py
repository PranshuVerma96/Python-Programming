# 25. Using arithmetic operators: (a) write a program that takes a radius as input and finds the area of a
# # circle (5); (b) write a program that finds the square and cube of a number (5). [10]

import math as m
radius = float(input("Enter the radius : "));

area = m.pi*radius * radius

print("The area is : ", area)


# second program 
side = float(input("Enter the side : "))
squre = side * side
cube = side * side * side 

print("the cube is : ", cube)
print("the square is : " , squre)
