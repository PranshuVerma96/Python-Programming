# 38. Classes and constructors: 
# (a) make a Student class with suitable attributes and a method to show
# them (5); 
# (b) create an object through a parameterized constructor and print its data (5). [10]

# class is concept in python which is used to reuse the code 
# python is an object oriented languages , allowing you to structure your code using classes and objects for better orgnaization and reusability

# constructor is a method which is inslize the class behaiour and data 
class Animal :
  def __init__(self,name,Age):
    self.name = name
    self.age = Age
   
  def Bark(self):
    print("Animal can barks like dog")
  
  def Walk(self):
    print("Animal can walking")
  
a1 = Animal("Dog",23)

a1.Bark()
a1.Walk()       


# second question 
# first we inslize the no parameterize method 

class Dog:
    def __init__(self):
      pass
     
    def greet(self):
       print("Dog can work ")  


d1 = Dog()
d1.greet()

# inslize the parameterize contructor 

class Person:
  def __init__(self,name,age):
    self.name = name
    self.age = age
  
  def Behaviour(self):
      print("how look like today : " , self.name)
      print("how was you old : ", self.age)


p1 = Person("PRanshu", 23)

p1.Behaviour()       
     
    
    
