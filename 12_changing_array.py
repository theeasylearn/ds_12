import numpy as np

arr = np.array([10, 20, 30])
print(arr)

#change 0th and 1st value in array 
arr[0:2] = [100,200]
print(arr)

#change value as per relational expression 
arr[arr>=100] = 0
print(arr)


