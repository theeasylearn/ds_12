import pandas as pd 

s1 = pd.Series([10,20,30,40,50,10,60,10,None])
print("Most Frequent value ",s1.mode())

print("Count of values ",s1.count())
print("Standard Deviation ",s1.std())
print("Standard Variation ",s1.var())
print(s1.notnull())
print(s1.fillna(0))

print("Original Series \n",s1)
s1 = s1.dropna()
print("Series without None \n",s1)
