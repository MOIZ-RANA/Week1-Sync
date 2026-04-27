import pandas as pd
df=pd.read_csv("Titanic-Dataset.csv")
df_new=df.loc[df["Cabin"].isnull()]
# print(df.tail(10))
print(df_new["Cabin"])