# import library yang dibutuhkan
import pandas as pd
from pathlib import Path

# membaca data mentah
df = pd.read_csv(Path("data")/"movies.csv", sep=",")

# perbaiki data type
df["release_date"] = pd.to_datetime(df["release_date"]) 

# simpan hasil
df.to_csv(Path("Data_2")/"movies_cleaned_3.csv", index=False)