import streamlit as st
import pickle

# -------------------------------
# MODEL FUNCTION (merged here)
# -------------------------------
def returnPrices(a, b, c, d, e):
    with open("kholi_brain", "rb") as f:
        model = pickle.load(f)
    value = model.predict([[a, b, c, d, e]])
    return value


# -------------------------------
# STREAMLit UI
# -------------------------------
st.set_page_config(page_title="ODI Runs Prediction", layout="centered")

st.title("ODI Runs Prediction App")
st.write("Enter the player's statistics to get the expected ODI runs.")

# Inputs
YEAR = st.number_input("YEAR", min_value=1990, max_value=2030, step=1)
INNINGS = st.number_input("INNINGS", min_value=0, max_value=500, step=1)
AVERAGE = st.number_input("AVERAGE", min_value=0.0, max_value=200.0, step=0.1, format="%.2f")
STRIKERATE = st.number_input("STRIKERATE", min_value=0.0, max_value=300.0, step=0.1, format="%.2f")
HIGHSCORE = st.number_input("HIGHSCORE", min_value=0, max_value=300, step=1)

# Button
if st.button("Predict ODI Runs"):
    value = returnPrices(int(YEAR), int(INNINGS), float(AVERAGE), float(STRIKERATE), int(HIGHSCORE))
    st.success(f"Expected ODI Runs : {value[0]}")
