import streamlit as st
import pandas as pd
from methods.topsis import topsis
from config.criteria import benefit, cost, criteria

st.title("🏆 Hasil Ranking TOPSIS")

# =========================
# 1. CEK DATA
# =========================
if "data_raw" not in st.session_state:
    st.warning("Upload data dulu di halaman Input Data!")
    st.stop()

df_raw = st.session_state["data_raw"].copy()

st.subheader("📌 Data Awal")
st.dataframe(df_raw)

# =========================
# 2. VALIDASI KOLOM
# =========================
required_cols = ["Alternatif", "C1", "C2", "C3", "C4", "C5", "C6", "C7"]

missing = [col for col in required_cols if col not in df_raw.columns]

if missing:
    st.error(f"Kolom tidak lengkap: {missing}")
    st.stop()

# =========================
# 3. SET INDEX
# =========================
df_raw = df_raw.set_index("Alternatif")

# =========================
# 4. RENAME KOLOM
# =========================
df_raw = df_raw.rename(columns={
    "C1": "WIN%",
    "C2": "PTS",
    "C3": "REB",
    "C4": "AST",
    "C5": "STL",
    "C6": "BLK",
    "C7": "TOV"
})

# =========================
# 5. AMBIL KOLOM SESUAI URUTAN
# =========================
df = df_raw[criteria]

# =========================
# 6. CLEANING DATA (AMAN)
# =========================
for col in df.columns:
    df[col] = (
        df[col]
        .astype(str)
        .str.replace("%", "", regex=False)
        .str.replace(",", ".", regex=False)
    )
    df[col] = pd.to_numeric(df[col], errors="coerce")

# =========================
# 7. NORMALISASI WIN%
# =========================
df["WIN%"] = df["WIN%"].apply(lambda x: x/100 if x > 1 else x)

# =========================
# 8. DROP NULL
# =========================
df = df.dropna()

st.subheader("✅ Data Siap Perhitungan")
st.dataframe(df)

# =========================
# 9. CEK BOBOT
# =========================
if "weights" not in st.session_state:
    st.warning("Masukkan bobot dulu di halaman BWM Weight!")
    st.stop()

weights = st.session_state["weights"]

# 🔥 VALIDASI URUTAN BOBOT
weights_list = [weights[col] for col in criteria]

st.subheader("⚖️ Bobot Digunakan")
st.write(dict(zip(criteria, weights_list)))

# =========================
# 10. HITUNG TOPSIS
# =========================
result = topsis(df, weights, benefit, cost)

# =========================
# 11. OUTPUT HASIL
# =========================
st.subheader("🏆 Ranking Hasil TOPSIS")
st.dataframe(result)

st.subheader("🥇 Top 5 Alternatif Terbaik")
st.dataframe(result.head(5))