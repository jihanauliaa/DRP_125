# analisis.py
import pandas as pd
from pathlib import Path

df = pd.read_csv((Path("Data")/"movies_clean.csv"), sep=",", parse_dates=["release_date"])

print(df.shape)
print(df.dtypes)

tgl = df["release_date"].dt.year.value_counts().sort_index()
print(tgl)

# menghitung KPI
total_vote = df["vote_count"].sum()
jumlah_film = df["id"].nunique()

vote_film_bagus = df[df["vote_average"] >= 7.5]["vote_count"].sum() 

rasio_vote_bagus = vote_film_bagus / total_vote
rata_rata_vote = total_vote / jumlah_film

rata_rating = df["vote_average"].mean() 
rata_popularitas = df["popularity"].mean()

print(f"Total Vote: {total_vote:,}")
print(f"Jumlah Film: {jumlah_film:}")
print(f"Rasio Vote Bagus: {rasio_vote_bagus:.1%}")
print(f"Rata-rata Vote: {rata_rata_vote:.0f}")
print(f"Rata-rata Rating: {rata_rating:.2f}")
print(f"Rata-rata Popularitas: {rata_popularitas:.2f}")

# group
df["tahun"] = df["release_date"].dt.year
per_kelompok = (df.groupby("tahun").agg({"vote_count": "sum", "popularity": "sum"}).sort_values("vote_count", ascending=False))

per_kelompok["rasio"] = (per_kelompok["popularity"] / per_kelompok["vote_count"])

# ringkas
ringkas = (df.groupby("release_date").agg(total_vote=("vote_count", "sum"), banyak_film=("id", "count"), rata_rating=("vote_average", "mean")).sort_values("total_vote", ascending=False))

# data untuk grafik tren
per_tahun = df.groupby("tahun", as_index=False)["vote_count"].sum()
print(per_tahun.head(3))

# pertumbuhan antarperiode
per_tahun = (df.groupby("tahun")["vote_count"].sum())

pertumbuhan = per_tahun.pct_change()
print(pertumbuhan)

# pivot tabel
df["tahun"] = df["release_date"].dt.year
df["bulan"] = df["release_date"].dt.month
tabel = df.pivot_table(index="bulan", columns="tahun", values="vote_count", aggfunc="sum",)

tabel["tumbuh"] = (tabel[2016]/tabel[2015] - 1)
print(tabel)

# 5 kelompok dengan nilai tertinggi
top_5 = df.groupby("title")["popularity"].sum().nlargest(5)
print(top_5)

# porsi tiap kategori (0-1)
df["tahun"] = df["release_date"].dt.year
porsi = (df.groupby("title").value_counts(normalize=True))