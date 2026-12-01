import pandas as pd

s = pd.Series(
    [85, 90, 75],
    index=['A', 'B', 'C']
)

print(s.index)
