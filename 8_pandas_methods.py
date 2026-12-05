import pandas as pd 
s1 = pd.Series([10,20,30,40,50,10,50,10])

print(s1.duplicated()) 

s1 = s1.drop_duplicates()
print(s1)

s1 = s1.replace(10,100)
print(s1)

print(s1.cumsum())

print(s1.cumprod())

print(s1.clip(20,40))