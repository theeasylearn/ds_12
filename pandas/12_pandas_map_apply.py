import pandas as pd 

#create a series which has 10 value of string ("yes", "no", "maybe") of them repeat
responses = pd.Series(["yes", "no", "maybe", "yes", "no", "maybe", "yes", "no", "maybe", "yes"])
print("Original responses:", responses)
response = responses.map({"yes": 1, "no": 0, "maybe": -1})
print("Mapped responses:", response)

#create a series has 10 values of string but actually they are numbers in string format
numbers_str = pd.Series(["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])
print("Original numbers in string format:", numbers_str)
# numbers = numbers_str.apply(lambda x: int(x)) or 
numbers = numbers_str.apply(int)
print("Converted numbers:", numbers)

#create a series which has 5 value at the interval of 10    
interval_series = pd.Series([10, 20, 30, 40, 50])
print("Interval series:", interval_series)
print("1st quantile of the series:", interval_series.quantile(0.25))
print("2nd quantile of the series:", interval_series.quantile(0.5))
print("3rd quantile of the series:", interval_series.quantile(0.75))
print("4th quantile of the series:", interval_series.quantile(1.0))

#create a series which 5 number from 1 to 5
number_series = pd.Series([1, 2, 3, 4, 5])
#create a series which 5 number from 2 to 10 interval of 2
double_series = pd.Series([2, 4, 6, 8, 10])

print("corr between number_series and double_series:", number_series.corr(double_series))
print("cov between number_series and double_series:", number_series.cov(double_series))

s1 = pd.Series([1, 2, 3,10,50])
print("skewness of s1:", s1.skew())
print("kurtosis of s1:", s1.kurt())
s2 = pd.Series([1.123, 2.123, 3.123, 4.123, 5.123])
print(s2.round(2))

print("2 largest number from interval_series:", interval_series.nlargest(2))
print("2 smallest number from interval_series:", interval_series.nsmallest(2))
print("rank of each number in interval_series:", interval_series.rank())
print("2 random number from interval_series:", interval_series.sample(2,random_state=42))