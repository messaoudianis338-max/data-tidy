import pandas as pd 
df=pd.read_csv("test_data.csv")
print(df)
print(df.duplicated())
print(df.duplicated().sum())
df = df.drop_duplicates()
print("--- الجدول بعد التنظيف ---")
print(df)
df.to_csv("cleaned_data.csv", index=False)