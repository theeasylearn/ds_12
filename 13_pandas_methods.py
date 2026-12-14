import pandas as pd 

#create a series which has 5 values start from 10 to 50 with interval of 10
s = pd.Series([10, 20, 30, 40, 50])
print("Original interval series:", s)

print("Series as numpy array:", s.to_numpy())
print("Series as dataframe:", s.to_frame("Marks"))

# data filtering using where and mask function and other comparison functions
# where function is used to replace the value in series which do not meet with condition
print("replace value in series by 0 which is above 20", s.where(s <= 20, 0))
# mask function is used to replace the value in series which do meet with condition (opposite of where function)
print("replace value in series by 0 which is above 20", s.mask(s > 20, 0))


print("is there value above 50 in series:",(s > 50).any())
print("is there value below 40 in series:",(s < 40).any())

print("is there value above 50 in series:",s.gt(50).any())
print("is there value below 40 in series:",s.lt(40).any())

print("is there value above less then or equal to 50 in series:",s.le(50).any())
print("is there value above or equal to 40 in series:",s.ge(40).any())

print("is there all value above 50 in series:",(s > 50).all())
print("is there all value above 50 in series:",s.gt(50).all())


