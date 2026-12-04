import pandas as pd
print(pd.__version__)
d = [1,2,3,4]
series = pd.Series(d)
print(series)
df= pd.read_csv(r"C:\Users\ASUS\Downloads\data.csv")
print(df.to_string())