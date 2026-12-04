# import library yang dibutuhkan
import pandas as pd
from pathlib import Path

# membaca data mentah
df = pd.read_csv(Path("data")/"movies.csv", sep=",")

# perbaiki data yang kurang
df["overview"] = df["overview"].fillna("No Overview")

# simpan hasil
df.to_csv(Path("Data_2")/"movies_cleaned_4.csv", index=False)