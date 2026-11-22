import pandas as pd

df = pd.read_csv("movies.csv",)

print(df.shape)

print(df.head())

# cek kesehatan data
df.info()
print(df.isna().sum())

# cek duplicate
print("jumlah data duplicate", df.duplicated().sum())

# penulisan
print(df["title"].value_counts())

# cek kolom dengan type float atau int
print(df[["id","popularity"]].describe())

# hapus duplicate
df = df.drop_duplicates()
df.info()

# perbaiki penulisan
df["title"] = df["title"].str.title()
print(df["title"].value_counts())

# perbaiki Dtype
df["release_date"] = pd.to_datetime(df["release_date"])
df.info()

# perbaiki data yang kurang
df["overview"] = df["overview"].fillna("No Overview")
df.info()

# data bersih
df.to_csv("movies_clean.csv", index=False)
print("data bersih tersimpan di movies_clean.csv")
