import pandas as pd 

#create list which has fruit names in mixed case
fruits = ['  Apple  ', 'banana', '  Cherry  ', 'date', 'Elderberry','Pineapple', '  Mango  ', 'nectarine', 'Orange', 'papaya', 'Quince', 'raspberry', 'Strawberry', 'tangerine', 'Ugli fruit', 'vanilla', 'Watermelon', 'Xigua', 'Yam', 'Zucchini']

#print original list
print("Original list:", fruits)

#create series from the list
f = pd.Series(fruits)

f = f.str.strip()  # Remove leading and trailing whitespace
print("List after stripping whitespace:", f.tolist())

print("Series in lower case",f.str.lower())
print("Series in upper case",f.str.upper())
print("Series in title case",f.str.title())
print("Series each item length",f.str.len())
print("do series contains 'berry'?",f.str.contains('berry'))
print("Replace berry with fruit",f.str.replace('berry','fruit'))