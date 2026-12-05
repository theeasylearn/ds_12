import pandas as pd 

p1 = pd.Series([10,20,40,None],index=['a','b','c','d'])
p2 = pd.Series([1,2,3,4],index=['a','b','c','d'])

print(p1,p2)

add = p1.add(p2,fill_value=0)
print("Addition ",add)

sub = p1.sub(p2,fill_value=0)
print("Subtraction \n",sub)


mul = p1.mul(p2,fill_value=0)
print("Multiplication \n",mul)


div = p1.div(p2,fill_value=0)
print("Division \n",div)

pow = p2.pow(2,fill_value=0)
print("Power \n",pow)

sum = p1.sum()
print("sum = ",sum)

mean = p1.mean()
print("mean value (average) ",round(mean,2))

meadian = p1.median()
print("median value ",meadian)

