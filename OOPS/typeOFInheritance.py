# there we are talk about type of inheritance 

# single level inheritance here only one parent class can inherit properties of one class which is inherited is called parent class and and which class inherit cass child class 




class Parent:
  def __init__(self,name,age):
    self.name = name
    self.age = age
  def advise(self):
    print("We always obey of parent advise ")
    
  def Help(self):
    print("We always help of parents")


class Child(Parent):
  def __init__(self,name,age):
    super().__init__(name,age)
  
  def work(self):
    print("Child should to do his work carefully")


c1 = Child("dia",34)

c1.advise()
c1.Help()
c1.work()   


# multiple inheritance here child class inherit the properites from two class 

class Animal:
  def __init__(self):
    pass
  def Walk(self):
    print("Animal can walk")

class Dog:
  def __init__(self):
    pass
  def bark(self):
    print("Dog can work ")


class puppy(Animal,Dog):
   def __init__(self):
     pass
   
   def wish(slef):
     print("Puppy is a animal and dog also")
    
  
p = puppy()
p.bark()
p.wish()
p.Walk()


# multilevel inhertance 

class Computer:
  def __init__(self):
    pass
    
  def perform(self):
    print("Computer performance is well")
    
class laptop(Computer):
  def __init__(self):
    pass
  def perfrom2(self):
    print("Laptop perform well than computer ")
    

class mobile(laptop):
  def __init__(self):
    pass
  def perform3(self):
    print("Mobile is not better than computer or laptop")


    
m = mobile()

m.perform()
m.perfrom2()
m.perform3()


# hierarchical inheritance in which one class which is parent class inherted by many class 

class Vichle:
  def __init__(self):
    pass
  
  def drive(self):
    print("Vichle can drive easily")
    
    
class Car(Vichle):
  def __init__(self):
    pass
  
  def Spped(self):
    print("Car is a speed bla vichle")

class Bike(Vichle):
  def __init__(self):
    pass
  
  def siter(self):
    print("Bike is a two seeater")
  
 
c1 = Car()
c1.Spped()
c1.drive()

b1 = Bike()
b1.drive()
b1.siter()           
    
    
# hybrid inheritance is nothing but it is just only comnination of two inhertance 

class Boy:
  def __init__(self):
    pass
  def Cry(self):
    print("Boy no cry")

class girl(Boy):
  def __init__(self):
    pass
  def weap(self):
    print("Girl is ever cry or ever not")
    

class baby2:
  def __init__(self):
    pass
    
  def cute2(self):
    print("Ever baby has cute ")
    
class baby(Boy,baby2):
  def __init__(self):
    pass
  
  def cute(self):
    print("Baby is alwys cute")
    
g = girl()
g.weap()
g.Cry()

b2 = baby()

b2.Cry()

b2.cute()  
b2.cute2()  


          
   
      
         
            
      
    
