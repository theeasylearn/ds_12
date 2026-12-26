import pandas as pd

data = {
    'maths': [85, 42, 76, 35, 90],
    'science': [78, 50, 82, 40, 88],
    'english': [90, 45, 75, 30, 92],
}

df = pd.DataFrame(data)
print(df)
#convert it into array
X = df.to_numpy(dtype='int32')
print(X)
print(X.shape,X.dtype)
