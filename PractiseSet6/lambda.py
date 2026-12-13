# 3. What is a lambda function for? Mention two cases where a small anonymous function comes in handy

# A lambda function is a small anonymous function in Python, defined using the lambda keyword. It can take multiple arguments but contains only one expression, which is returned automatically.

square = lambda x : x*x
print(square(5))

myList = [10,20,30,40,50]
result = list(map(lambda x : x*x , myList))
print(result)

# define the cube function 
def cube(a):
  return a*a*a
result2 = list(map(cube,myList))
print(result2)
