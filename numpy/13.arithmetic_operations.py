import numpy as np
#both array must be of same shape 
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])
print(a)
print(b)

print(a*b)
print(a+b)
print(a-b)
print(a/b)

#scaler operation
print(a+2)
print(a-2)
print(a*3)
x = a / 3
print(x)

print(np.sqrt(a))
print(np.log(a))
print(np.sin(a))
print(np.cos(a))
print(np.tan(a))

#relational operator 
print(a>=20)
print(a<=20)

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print(A@B)
print(np.dot(A,B))

arr = np.array([10, 20, 30, 40, 50])

print("sum ",np.sum(arr))
print("mean(average) ",np.mean(arr))
print("minimum ",np.min(arr))
print("maximum ",np.max(arr))
