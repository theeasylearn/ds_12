import pandas as pd 
list = [100, -20, 300, 40, -50, 600, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200]

#create series 
s1 = pd.Series(list,index=['Amit', 'Rahul', 'Priya', 'Neha', 'Rajesh', 'Pooja', 'Kiran', 'Sneha', 'Vijay', 'Anjali', 'Rohan', 'Divya', 'Suresh', 'Meena', 'Arjun', 'Kavita', 'Manish', 'Riya', 'Vivek', 'Nisha'])
print(s1)

s1 = s1.abs()
print(s1)

print(s1.idxmax())
print(s1.idxmin())

print("maximum value ",s1.max())
print("minimum value ",s1.min())
print("lengh of series ",len(s1))
print("sorted values ",s1.sort_values())
print("sorted values by index ",s1.sort_index())
