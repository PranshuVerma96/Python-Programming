# polymorphism means one name , many forms 
# In simple words, the same method can perform different tasks depending on which object calls it.

class dog:
  def sound(self):
    print("Dog Barks")
    
class cat:
  def sound(self):
    print("Cat meows") 
    
# create objects 
d1 = dog()
c1 = cat()

d1.sound()
c1.sound()

