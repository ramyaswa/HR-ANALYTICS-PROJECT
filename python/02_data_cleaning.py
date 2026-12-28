import pandas as pd

# Load dataset
df = pd.read_csv("dataset/raw/archive/WA_Fn-UseC_-HR-Employee-Attrition.csv")

#checking missing values
print(df.isnull())
print(df.isnull().sum())
#checking duplicate records
print(df.duplicated)
#satistical summary
print(df.describe())


df.to_csv("dataset/cleaned/HR_Cleaned.csv",index=False)