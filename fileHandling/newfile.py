file = open("student.txt", "w")
file.write("Hello my name is pranshu")
file.close()

file = open("student.txt", "r")
print(file.read())
file.close()