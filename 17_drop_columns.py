import pandas as pd

data = {
    'student_id': [101, 102, 103, 104, 105],
    'name': ['Amit', 'Priya', 'Rahul', 'Neha', 'Karan'],
    'age': [20, 21, 19, 22, 20],
    'marks': [85, 42, 76, 35, 90],
    'attendance': [90, 65, 85, 50, 95],
    'result': [1, 0, 1, 0, 1]
}
df = pd.DataFrame(data) 
print(df)

#create dataframe for input 
X = df.drop(columns=['student_id','result','name'])
print("input features")
print(X)
Y = df['result']
print(Y)
