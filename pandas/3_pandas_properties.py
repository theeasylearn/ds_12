import pandas as pd 

s1 = pd.Series([10,20,30,40,50,60,70,80],index=['a','b','c','d','e','f','g','h'],name='numbers')
# print(s1)

print(s1.index) #print only indexes such a,b,c etc
print(s1.values) #print only values 10,20,30 etc
print(s1.ndim)
print(s1.shape)
print(s1.size)
print(s1.hasnans)
print(s1.is_unique)
print(s1.dtype)