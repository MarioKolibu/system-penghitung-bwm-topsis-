import streamlit as st
from methods.bwm import hitung_bwm

st.title("⚖️ BWM Weight")

criteria = ["WIN%", "PTS", "REB", "AST", "STL", "BLK", "TOV"]

st.subheader("Pilih Best & Worst")
best = st.selectbox("Best", criteria)
worst = st.selectbox("Worst", criteria)

# =========================
# BO (Best → Others)
# =========================
st.subheader("Best → Others (BO)")
bo = []

for i, c in enumerate(criteria):
    val = st.number_input(
        f"{best} dibanding {c}",
        min_value=1,
        max_value=9,
        value=1,
        key=f"bo_{i}"   # 🔥 FIX DISINI
    )
    bo.append(val)

# =========================
# OW (Others → Worst)
# =========================
st.subheader("Others → Worst (OW)")
ow = []

for i, c in enumerate(criteria):
    val = st.number_input(
        f"{c} dibanding {worst}",
        min_value=1,
        max_value=9,
        value=1,
        key=f"ow_{i}"   # 🔥 FIX DISINI
    )
    ow.append(val)

# =========================
# HITUNG
# =========================
if st.button("Hitung Bobot BWM"):
    weights = hitung_bwm(bo, ow)
    st.session_state["weights"] = weights

    st.success("Bobot berhasil dihitung!")
    st.write(weights)