import pandas as pd
from sklearn.preprocessing import StandardScaler
customers = [
    {"customer_id": 1, "salary": 25000, "credit_score": 650},
    {"customer_id": 2, "salary": 35000, "credit_score": 720},
    {"customer_id": 3, "salary": 45000, "credit_score": 680},
    {"customer_id": 4, "salary": 55000, "credit_score": 750},
    {"customer_id": 5, "salary": 30000, "credit_score": 590},
    {"customer_id": 6, "salary": 65000, "credit_score": 800},
    {"customer_id": 7, "salary": 40000, "credit_score": 620},
    {"customer_id": 8, "salary": 80000, "credit_score": 850},
    {"customer_id": 9, "salary": 20000, "credit_score": 550},
    {"customer_id": 10, "salary": 95000, "credit_score": 780}
]

#create dataframe 
df = pd.DataFrame(customers)
df = df.drop(columns=['customer_id'])

#scale data
s = StandardScaler()
x_scaled = s.fit_transform(df)
print(x_scaled)