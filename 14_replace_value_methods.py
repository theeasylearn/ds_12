import pandas as pd
s = pd.Series([10, 20, 30,None, 40 ,None, 50])
print("Original interval series:", s)

print("replace None with Previous value in series:", s.ffill())
print("replace None with Next value in series:", s.bfill())
print("replace None with Interpolated value in series:", s.interpolate())

# create a series which has 10 values interval of 2 starting with 4 
s2 = pd.Series([4,6,8,10,12,14,16,18,20])
print("Difference between each value in series:", s2.diff())

print("Percentage change between each value in series:", s2.pct_change())

print("Shifted series:", s2.shift(2))