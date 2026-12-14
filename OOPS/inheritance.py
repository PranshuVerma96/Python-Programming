# 37. Inheritance and overriding: (a) build a simple base class and a derived class that show inheritance (5);
# (b) override one method in the derived class and show how the behaviour changes (5).


class Person :
  def __init__(self,name,age):
    self.name = name
    self.age = age
    
  def Speak(self):
    print("you can do it MR :" , self.name)  
    
  def Hard(self):
    print("you are a hard worker : ", self.name)  
  
  
class Student(Person):
  def __init__ (self,name,age,score): 
    super().__init__(name, age)
    self.score = score
  
  def greet(self):
    print("Every student Grow good marks : ", self.score)

# for creating object for all class 
p1 = Person("PRanshu", 45)

p1.Speak()

s1 = Student("Rohit",23,90)
s1.greet()

s1.Speak()
s1.Hard()


# second question method override 

class Animal:
  def __init__(self,name):
    self.name = name
   
    
  def Running(self):
    print("Animal can run : ", self.name)
    
  def Hearing(self):
    print("Animal can hear carfully : ",self.name)
    
  
class Dog(Animal):
  def __init__(self,name):
    super().__init__(name)
    
  def Running(self):
      print("Dog can runing properly than other animals " , self.name)
      
# now create the object of the class 
a1 = Animal("Dommy")
a1.Running()

d1 = Dog("Jackson")
d1.Running()
d1.Hearing()
    
        
    
