# first of all we perform 5 operation on the file 

# create a file ('x')

# file = open("data2.txt",'x')
# file.close()

# write some content to the fiel 
# file = open("data2.txt",'w')

# file.write("Hello python how are you")
# file.close()


# readind the content of the file 

# file = open('data2.txt','r')
# print(file.read())

# file.close()

# open the file in the append mode 
file = open('data2.txt','a')
file.write("\n I am learning pyton ")
file.close()

import os 
os.remove("data.txt")
