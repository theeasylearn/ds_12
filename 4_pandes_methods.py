import pandas as pd 
list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200]

#create series 
s1 = pd.Series(list,index=['Amit', 'Rahul', 'Priya', 'Neha', 'Rajesh', 'Pooja', 'Kiran', 'Sneha', 'Vijay', 'Anjali', 'Rohan', 'Divya', 'Suresh', 'Meena', 'Arjun', 'Kavita', 'Manish', 'Riya', 'Vivek', 'Nisha'])
print(s1)

#get 1st five values 
print(s1.head()) 

#get 1st ten values 
print(s1.head(10))

print("-"*100)

#get last five values 
print(s1.tail())

#get last seven values 
print(s1.tail(7))

my_list = s1.to_list()
print(my_list,len(my_list))

my_dict = s1.to_dict() 
print(my_dict)

print(type(s1))

print("-"*100)
print("output of describe function")
print("-"*100)
print(s1.describe())

string_list = ['10', '20', '30', '40', '50', '60', '70', '80', '90', '100']

s2 = pd.Series(string_list)
print(s2)

integer_list = s2.astype(int)
print(integer_list)


numeric_list = pd.Series( [1, 0, 1, 1, 0, 0, 1, 0, 1, 0])
#convert into boolean

boolean_list = numeric_list.astype(bool)
print(boolean_list)
