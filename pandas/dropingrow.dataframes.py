import pandas as pd

data = {
  'name' : ['pranshu','alok','anirus'],
  'marks' : [30,20,40]
  
}

df = pd.DataFrame(data)
result = df.drop(1)
print(result)
