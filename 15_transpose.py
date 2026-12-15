import pandas as pd
df = pd.DataFrame({'a': [1, 2],
                   'b': [3, 4]})
print("Original dataframe ")
print(df)
print("Transpose dataframe ")
print(df.T)
