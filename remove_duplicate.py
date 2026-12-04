# import library yang dibutuhkan
import pandas as pd
from pathlib import Path

# membaca data mentah
df = pd.read_csv(Path("data")/"movies.csv", sep=",")

# cek data duplikat
jumlah_duplikat_data = df.duplicated().sum()
print(f"jumlah data duplikat = {jumlah_duplikat_data}")
print()

# menghapus data duplikat
df = df.drop_duplicates()

# validasi data duplikat
jumlah_data_duplikat = df.duplicated().sum()
print(f"jumlah data duplikat setelah dilakukan drop_duplicated = {jumlah_data_duplikat}")
print()

# simpan hasil
df.to_csv(Path("Data_2")/"movies_cleaned.csv", index=False)