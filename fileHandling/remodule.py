import re

text = "Hello Pranshu"

result = re.match("Pranshu", text)

print(result)

result2 = re.search("Pranshu",text)
print(result2)

result3 = re.sub("Pranshu","Dia",text)
print(result3)
