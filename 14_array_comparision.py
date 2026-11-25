import numpy as np 

arr1 = np.array([1,2,3])
arr2 = np.array([1,2,4])
arr3 = np.array([10,20,30])
arr5 = np.array([[1,2,3]])

print(arr1 == arr2)
print(arr1 != arr2)
print(arr1 < arr2)

print(np.all(arr1 == arr2)) #False
print(np.any(arr1 == arr2)) #True
print(np.all(arr3 > arr1)) #True
print(np.all(arr1 < arr3)) #True

print(np.array_equal(arr1,arr2))

arr4 = np.array([1,2,3])
print(np.array_equal(arr1,arr4))

arr5 = np.array([[1,2,3]])
print(np.array_equal(arr1,arr5))


