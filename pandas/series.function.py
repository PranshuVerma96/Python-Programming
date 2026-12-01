import pandas as pd
data = [10,20,304,40,50]
s = pd.Series(data)
print(s)

print(pd.Series.sum(s))
print(pd.Series.min(s))
print(pd.Series.max(s))
print(pd.Series.mean(s))
print(s.values)
