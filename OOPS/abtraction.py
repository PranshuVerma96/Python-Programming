# abstraction means hiding internal implementation details and showing only essential feature to the user.

from abc import ABC,abstractmethod

class Animal:
  @abstractmethod
  def sound(self):
    pass
  
class Dog(Animal):
   def sound(self):
     print("Dog barks")
     
class Cat(Animal):
  def sound(self):
    print("Cat mews")
    
c1 = Cat()
d1 = Dog()

d1.sound()
c1.sound()         
    
  
