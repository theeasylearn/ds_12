import numpy as np
arr = np.array([[10, 20, 30], [40, 50, 60]])
print(arr)

#accessing array 
#access 0th row 0th column 
print(arr[0,0])
print(arr[0][0])

#access 1st row  all column 
print(arr[0,:])
#access 2nd row  all column 
print(arr[1, :])

#access 1st column of all all rows
print(arr[:, 0])

#access 1st column of all all rows
print(arr[:, 1])

#filter array (get value as per relational expression)
#get all values below 40
print(arr[arr<40])

#get all values above 30
print(arr[arr>30])
