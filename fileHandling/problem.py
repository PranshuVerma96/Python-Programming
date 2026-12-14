# 4. Text-file handling:
# (a) distinguish read, write and append modes (5); 
# (b) explain the right order of  opening, processing and closing a file (5); 
# (c) write a program that writes two lines to a file, appends a third and then prints the whole content (6). [9B]

# firt of all we create a fiele 

# file = open("data.txt",'x')
# file.close()

# fist of we write someting inside the fiel 

# file = open("data.txt",'w')
# file.write("Hello how are you how can I help you ")
# file.close()

# open file in the read mofe 
# file = open('data.txt','r')
# print(file.read())
# print(file.readline())
# file.close()

file = open('data.txt','a')
file.write("\n papa ki pari")

file.close()

