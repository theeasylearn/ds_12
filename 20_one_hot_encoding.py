import pandas as pd
from sklearn.preprocessing import OneHotEncoder
data = {
    'city': [
        'Delhi',
        'Pune',
        'Baroda',
        'Delhi',
        'Pune',
        'Baroda',
        'Delhi',
        'Pune',
        'Baroda',
        'Delhi'
    ]
}

df = pd.DataFrame(data)

print(df)
encoder = OneHotEncoder(handle_unknown='ignore',sparse_output=False)
encoder.fit(df)
Y =  pd.DataFrame({
    'city': [
        'Delhi',
        'Pune',
        'Baroda',
        'Bhavnagar',
        'Rajkot',
    ]
})
print(encoder.transform(Y))