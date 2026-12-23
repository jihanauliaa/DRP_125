import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dashboard Top Rated Movies TMDB", page_icon=":clapper:", layout="wide")
st.title("Dashboard Top Rated Movies TMDB") 

# dataset hasil pembersihan
@st.cache_data
def load_data(path:str) -> pd.DataFrame:
    df = pd.read_csv(path)
    # ekstrak tahun dari release_date
    if "release_date" in df.columns:
        tanggal = pd.to_datetime(df["release_date"], errors="coerce")
        df["release_year"] = tanggal.dt.year
    return df

df = load_data("Data/movies_clean.csv")
df_filtered = df.copy() 

# filter interaktif di sidebar
st.sidebar.header("Filter Data")

if "release_year" in df_filtered.columns and df_filtered["release_year"].notnull().any():
    min_year = int(df_filtered["release_year"].dropna().min())
    max_year = int(df_filtered["release_year"].dropna().max())
    if min_year < max_year:
        selected_year_range = st.sidebar.slider("Rentang Tahun Rilis", min_value=min_year, max_value=max_year, value=(min_year, max_year))
        df_filtered = df_filtered[(df_filtered["release_year"] >= selected_year_range[0]) & (df_filtered["release_year"] <= selected_year_range[1])]

if "vote_average" in df_filtered.columns:
    min_vote = float(df_filtered["vote_average"].min())
    max_vote = float(df_filtered["vote_average"].max())
    if min_vote < max_vote:
        selected_vote_range = st.sidebar.slider("Rentang Rating", min_value=min_vote, max_value=max_vote, value=(min_vote, max_vote))
        df_filtered = df_filtered[(df_filtered["vote_average"] >= selected_vote_range[0]) & (df_filtered["vote_average"] <= selected_vote_range[1])]

if "vote_count" in df_filtered.columns:
    min_vote_count = int(df_filtered["vote_count"].min())
    max_vote_count = int(df_filtered["vote_count"].max())
    if min_vote_count < max_vote_count:
        selected_vote_count_range = st.sidebar.slider("Rentang Jumlah Vote", min_value=min_vote_count, max_value=max_vote_count, value=(min_vote_count, max_vote_count))
        df_filtered = df_filtered[(df_filtered["vote_count"] >= selected_vote_count_range[0]) & (df_filtered["vote_count"] <= selected_vote_count_range[1])]
    
# KPI
st.subheader("Ringkasan KPI")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Jumlah Film", f"{len(df_filtered):,}")
k2.metric("Rata-rata Vote", f"{df_filtered['vote_average'].mean():.2f}" if len(df_filtered) else "0.00")
k3.metric("Rata-rata Vote Count", f"{df_filtered['vote_count'].mean():,.0f}" if len(df_filtered) else "0")
k4.metric("Rata-rata Popularitas", f"{df_filtered['popularity'].mean():.1f}" if len(df_filtered) else "0.0")

# pencarian judul
cari = st.text_input("Cari Judul Film", placeholder="Contoh: The Godfather")
df_view = (df_filtered[df_filtered["title"].astype(str).str.contains(cari, case=False, na=False)] if cari else df_filtered)

# TAB
menu_tab = st.radio("Pilih tampilan", ["Grafik & Pivot", "Top 10 & Detail Film", "Dataset Bersih"], horizontal=True)

if menu_tab == "Grafik & Pivot":
    if not df_view.empty and "release_year" in df_view.columns:
        pivot_rating = df_view.pivot_table(index="release_year", values="vote_average", aggfunc="mean").dropna()
        pivot_pop = df_view.groupby("release_year")["id"].count()

        c1, c2 = st.columns(2)
        c1. markdown("**Rata-rata Vote per Tahun Rilis**")
        c1.bar_chart(pivot_rating)
        c2.markdown("**Rata-rata Popularitas per Tahun Rilis**")
        c2.line_chart(pivot_pop)

        st.markdown("**Jumlah Film per Tahun Rilis**")
        jumlah_film = df_view.groupby("release_year")["id"].count()
        st.bar_chart(jumlah_film)
    else:
        st.warning("Tidak ada data yang cocok untuk filter saat ini.")

elif menu_tab == "Top 10 & Detail Film":
    if not df_view.empty:
        metrik = st.selectbox("Urutkan Top 10 berdasarkan", ["vote_average", "popularity", "vote_count"])
        top10 = df_view.sort_values(metrik, ascending=False).head(10)
        st.bar_chart(top10.set_index("title")[metrik])

        pilih_judul = st.selectbox("Lihat detail film", top10["title"].tolist())
        row = top10[top10["title"] == pilih_judul].iloc[0]
        st.markdown(f"{row['title']} ({row['release_date']})")
        st.caption(f"Rating: {row['vote_average']} | Vote Count: {int(row['vote_count']):,} | Popularity: {row['popularity']:.1f}")
        st.write(row["overview"])
    else:
        st.warning("Tidak ada data untuk ditampilkan.")

else:
    st.dataframe(df_view, use_container_width=True)
    st.download_button("Unduh CSV Terfilter", df_view.to_csv(index=False).encode("utf-8"), file_name="Movies_TMDB_Filtered.csv", mime="text/csv")