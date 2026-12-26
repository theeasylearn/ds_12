import pandas as pd 

#create a Series with 5 date objects
dates = pd.Series([pd.Timestamp('2023-01-01'), pd.Timestamp('2023-02-01'), pd.Timestamp('2023-03-01'), pd.Timestamp('2023-04-01'), pd.Timestamp('2023-05-01')])

# print dates
print("Original dates:", dates)

#print only days 
print(dates.dt.day)
print("only months ",dates.dt.month)
print("only years ",dates.dt.year)
print("dates in indian format ",dates.dt.strftime('%d-%m-%Y'))


#create another series with 5 values and labels
values = pd.Series([10, 20, 30, 40, 50], index=['a', 'b', 'c', 'd', 'e'])
print("Original values:", values)

print("Value in index a is ",values.loc['a'])
print("index of 20 is  ",values.iloc[1])
print("value at a index ",values.get('a'))
