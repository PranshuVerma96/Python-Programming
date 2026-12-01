from unittest import result

import pandas as pd
s = pd.Series([10,20,30],
              index = ['A','B','C'])
result = s.reindex(['A','B','C','D'])
print(result)
