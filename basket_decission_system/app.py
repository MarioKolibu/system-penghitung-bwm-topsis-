import streamlit as st

st.set_page_config(page_title="NBA Decision System", layout="wide")

# =========================
# TITLE
# =========================
st.title("🏀 NBA Team Ranking System")
st.markdown("### Decision Support System using **BWM & TOPSIS**")

# =========================
# INTRODUCTION
# =========================
st.markdown("""
This system is developed to assist in evaluating and ranking NBA basketball teams 
based on multiple performance criteria using decision-making methods.

The system applies:
- **Best Worst Method (BWM)** → to determine the weight of each criterion
- **TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)** → to rank the teams

""")

# =========================
# OBJECTIVE
# =========================
st.subheader("🎯 Objective")
st.markdown("""
The objective of this system is to:
- Analyze team performance based on statistical data
- Determine the importance (weight) of each criterion
- Rank NBA teams objectively using multi-criteria decision-making methods
""")

# =========================
# CRITERIA
# =========================
st.subheader("📊 Criteria Used")
st.markdown("""
The evaluation is based on the following criteria:

- **WIN%** → Win percentage  
- **PTS** → Points per game  
- **REB** → Rebounds  
- **AST** → Assists  
- **STL** → Steals  
- **BLK** → Blocks  
- **TOV** → Turnovers  

Note:
- All criteria are **benefit**, except **TOV**, which is a **cost criterion**
""")

# =========================
# WORKFLOW
# =========================
st.subheader("⚙️ System Workflow")
st.markdown("""
1. Upload raw dataset (CSV/Excel)  
2. The system automatically cleans and prepares the data  
3. Input weights using BWM approach  
4. Process ranking using TOPSIS method  
5. Display ranking results and analysis  

""")

# =========================
# METHODS EXPLANATION
# =========================
st.subheader("🧠 Methods Overview")

st.markdown("""
**🔹 Best Worst Method (BWM)**  
Used to determine the optimal weights of criteria by comparing the most important 
(best) and least important (worst) criteria.

**🔹 TOPSIS Method**  
Ranks alternatives based on:
- Distance from the ideal positive solution (best)
- Distance from the ideal negative solution (worst)

The best alternative is the one closest to the ideal solution and farthest from the negative solution.
""")

# =========================
# NOTE
# =========================
st.info("""
💡 This system supports raw data input and performs automatic preprocessing 
such as data cleaning, normalization, and column selection before analysis.
""")