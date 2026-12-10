import pandas as pd

#create a series which has 10 number 3 of them repeat
numbers = pd.Series([1, 2, 3, 4, 5, 3, 6, 7, 3, 1,None,None])

print("Original numbers:", numbers)

print("Unique numbers in the series:", numbers.unique())

print("Number of unique values:", numbers.nunique())

print("Count of each unique value in the series:\n", numbers.value_counts())

print("check whether 1,2,3 are in the series or not:", numbers.isin([1, 2, 3]))

print("check whether all values are in range of 1 to 5:", numbers.between(1, 5))

