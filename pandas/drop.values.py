import pandas as pd

s = pd.Series(
    [10, 20, 30, 40],
    index=['A', 'B', 'C', 'D']
)

result = s.drop('B')

print(result)
