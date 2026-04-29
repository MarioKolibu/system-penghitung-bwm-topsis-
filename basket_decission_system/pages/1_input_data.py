import streamlit as st
import pandas as pd
import io

st.title("📥 Input Data")

uploaded = st.file_uploader("Upload File", type=["csv", "xlsx"])

def read_csv_robust(file):
    """Baca CSV dengan delimiter campuran (',' atau ';')"""
    text = file.read().decode("utf-8", errors="ignore")
    lines = text.splitlines()

    rows = []
    for line in lines:
        if line.strip() == "":
            continue

        # pilih delimiter yang paling banyak di baris itu
        if line.count(";") > line.count(","):
            parts = line.split(";")
        else:
            parts = line.split(",")

        rows.append([p.strip() for p in parts])

    return pd.DataFrame(rows)

if uploaded:
    try:
        # =========================
        # 1. LOAD FILE TANPA ERROR
        # =========================
        if uploaded.name.endswith(".csv"):
            df = read_csv_robust(uploaded)
        else:
            df = pd.read_excel(uploaded, header=None)

        # =========================
        # 2. HAPUS BARIS KOSONG
        # =========================
        df = df.dropna(how="all")

        # =========================
        # 3. CARI HEADER "Alternatif"
        # =========================
        header_row = None
        for i in range(len(df)):
            row = df.iloc[i].astype(str).str.strip().values
            if "Alternatif" in row:
                header_row = i
                break

        if header_row is None:
            st.error("Header 'Alternatif' tidak ditemukan!")
            st.stop()

        # =========================
        # 4. SET HEADER
        # =========================
        df.columns = df.iloc[header_row]
        df = df[(header_row + 1):].reset_index(drop=True)

        # =========================
        # 5. CLEAN KOLOM
        # =========================
        df.columns = df.columns.astype(str).str.strip()

        # hapus kolom kosong / aneh
        df = df.loc[:, df.columns.notna()]
        df = df.loc[:, df.columns != ""]
        df = df.loc[:, ~df.columns.str.contains("Unnamed", na=False)]

        # =========================
        # 6. VALIDASI KOLOM
        # =========================
        required_cols = ["Alternatif", "C1", "C2", "C3", "C4", "C5", "C6", "C7"]

        missing = [c for c in required_cols if c not in df.columns]
        if missing:
            st.error(f"Kolom tidak lengkap: {missing}")
            st.write("Kolom terbaca:", df.columns.tolist())
            st.stop()

        df = df[required_cols]

        # =========================
        # 7. TAMPILKAN DATA ASLI
        # =========================
        st.subheader("📌 Data Asli (Sudah Dirapikan)")
        st.dataframe(df, use_container_width=True)

        # =========================
        # 8. CLEANING UNTUK PROSES
        # =========================
        df_clean = df.copy()

        for col in df_clean.columns:
            if col != "Alternatif":
                df_clean[col] = (
                    df_clean[col]
                    .astype(str)
                    .str.replace("%", "", regex=False)
                    .str.replace(",", ".", regex=False)
                )
                df_clean[col] = pd.to_numeric(df_clean[col], errors="coerce")

        # normalisasi C1 (WIN%)
        df_clean["C1"] = df_clean["C1"].apply(lambda x: x/100 if x > 1 else x)

        df_clean = df_clean.dropna()

        # =========================
        # 9. SIMPAN
        # =========================
        st.session_state["data_raw"] = df_clean

        st.success("Data siap digunakan untuk TOPSIS ✅")

    except Exception as e:
        st.error(f"Error: {e}")