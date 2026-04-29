import numpy as np

def hitung_bwm(bo, ow):
    """
    bo = list perbandingan Best ke Others
    ow = list perbandingan Others ke Worst
    """

    n = len(bo)

    # pendekatan sederhana (approximation)
    weights = []

    for i in range(n):
        w = 1 / (bo[i] * ow[i])
        weights.append(w)

    weights = np.array(weights)
    weights = weights / weights.sum()

    return dict(zip(
        ["WIN%", "PTS", "REB", "AST", "STL", "BLK", "TOV"],
        weights
    ))