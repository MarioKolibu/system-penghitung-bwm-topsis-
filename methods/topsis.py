import numpy as np
import pandas as pd

def topsis(df, weights, benefit, cost):
    X = df.values.astype(float)

    # =========================
    # 1. NORMALISASI (WAJIB INI)
    # =========================
    norm = np.sqrt((X**2).sum(axis=0))
    R = X / norm

    # =========================
    # 2. PEMBOBOTAN
    # =========================
    W = np.array([weights[col] for col in df.columns])
    V = R * W

    # =========================
    # 3. IDEAL POSITIF & NEGATIF
    # =========================
    A_plus = []
    A_minus = []

    for i, col in enumerate(df.columns):
        if col in benefit:
            A_plus.append(V[:, i].max())
            A_minus.append(V[:, i].min())
        else:  # COST
            A_plus.append(V[:, i].min())
            A_minus.append(V[:, i].max())

    A_plus = np.array(A_plus)
    A_minus = np.array(A_minus)

    # =========================
    # 4. JARAK
    # =========================
    D_plus = np.sqrt(((V - A_plus)**2).sum(axis=1))
    D_minus = np.sqrt(((V - A_minus)**2).sum(axis=1))

    # =========================
    # 5. NILAI PREFERENSI
    # =========================
    preference = D_minus / (D_plus + D_minus)

    result = pd.DataFrame({
        "Alternatif": df.index,
        "Preferensi (V)": preference
    })

    result = result.sort_values(by="Preferensi (V)", ascending=False)
    result["Ranking"] = range(1, len(result)+1)

    return result