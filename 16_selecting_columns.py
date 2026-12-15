import pandas as pd

df = pd.DataFrame({
    'Name': ['Amit', 'Rahul', 'Priya', 'Neha', 'Karan',
             'Pooja', 'Ravi', 'Sneha', 'Vijay', 'Anjali'],
    'Maths':   [85, 72, 91, 65, 78, 88, 45, 92, 55, 81],
    'Science': [78, 85, 89, 72, 68, 91, 52, 87, 61, 79],
    'English': [82, 68, 95, 80, 75, 85, 48, 90, 64, 88]
})

print(df)

# print only names 
only_names = df[['Name','Maths']]
print(only_names)
print(df[['Name','Science','English']])

#print those student who above 90 marks in maths
print(df[(df['Maths']>90)])

#print those student who less then 75 marks in Science
print(df[(df['Science']<75)])

print("-"* 100)
#print those student who 80 to 95 marks in English
print(df[(df['English']>=80) & (df['English']<=95)])
print("-"* 100)

#print student name and Maths marks of those student who got 85 or above in maths 

print(df.loc[(df['Maths']>=85),['Name','Maths']])

df = df.assign(total=df['Maths'] + df['Science'] + df['English'])
df = df.assign(average=round(df['total'] /3))

# df = df.drop(columns=['Maths'])
print(df)
