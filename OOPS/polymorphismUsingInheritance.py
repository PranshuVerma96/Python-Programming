# polymorphism Using inheritance (Method Overriding)

class Animal: 
  def sound(self):
    print("Animal makes a sound")
 
class Dog(Animal):
  def sound(self):
    print("Dog barks heavily")
    
class Cat(Animal):
  def sound(self):
    print("Cat meows")


d1 = Dog()
c1 = Cat()

d1.sound()
c1.sound()            
