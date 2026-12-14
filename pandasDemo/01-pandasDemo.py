import pandas as pd

p=pd.Series([1,8,3,4,5,6])
print(p)

course = pd.Series(["java","python","ruby"],index = ['a','b','c'])

print(course)
print(course["c1"])