# Dashboard Top Rated Movies TMDB (Streamlit)

Project mata kuliah **Data Raya dan Pemrograman**: mengeksplorasi dan menampilkan dataset **Top Rated Movies from TMDB** ('movies_clean.csv') sebagai dashboard interaktif dengan Streamlit.

## Cara Menjalankan

'''bash
# 1. aktifkan virtual environment
.venv\Scripts\activate            # Windows
source .venv/bin/activate         # macOS / Linux

# 2. pasang library (sekali saja)
pip install -r requirements.txt

# 3. (opsional) lihat hasil analisis di terminal
python analisis.py

# 4. jalankan dashboard -> terbuka di http://localhost:8501
py -m streamlit run app.py
'''
## Alur data

| Langkah | Skrip | Output (folder `data_2`) |
| --- | --- | --- |
| 1 | `remove_duplicate.py` | `movies_cleaned.csv` |
| 2 | `standardize_name.py` | `movies_cleaned_2.csv` |
| 3 | `fix_Dtype.py` | `movies_cleaned_3.csv` |
| 4 | `fix_overview.py` | `movies_cleaned_4.csv` |

`app.py` membaca `Data/movies_clean.csv`.

```
Dashboard Python/
├── Data/                      data mentah/awal
├── Data_2/                    folder data tambahan
├── movies.csv                 dataset mentah
├── movies_clean.csv           dataset bersih utama
├── analisis.py                analisis eksploratif di terminal
├── app.py                     dashboard Streamlit
└── requirements.txt           daftar library
```