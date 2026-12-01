import pandas as pd

s = pd.Series([40, 10, 30, 20])

# Sorting
print("Sorted Data:")
print(s.sort_values())

# Ranking
print("Rank:")
print(s.rank())
