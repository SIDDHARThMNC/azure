import pandas as pd

df = pd.read_csv("customer_segmentation.csv")
print(df.head(5))

print(df.isnull().sum())

df.info()
