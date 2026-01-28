import streamlit as st
import pandas as pd
import joblib

# load model
model = joblib.load("model.joblib")

st.title("🎓 Prediksi Nilai TKA")

st.write("Geser untuk mengisi data siswa")

# ===== INPUT SLIDER =====
jam = st.slider(
    "Jam belajar per hari",
    min_value=0,
    max_value=10,
    value=4
)

hadir = st.slider(
    "Persentase kehadiran (%)",
    min_value=0,
    max_value=100,
    value=80
)

bimbel = st.radio(
    "Mengikuti bimbel?",
    ["ya", "tidak"]
)

# ===== TOMBOL =====
if st.button("Prediksi Nilai TKA"):

    data_baru = pd.DataFrame(
        [[jam, hadir, bimbel]],
        columns=["jam_belajar_per_hari", "persen_kehadiran", "bimbel"]
    )

    prediksi = model.predict(data_baru)[0]

    # penyesuaian nilai
    if prediksi >= 60:
        prediksi = 100

    prediksi = max(0, min(100, prediksi))

    st.success(f"📊 Prediksi Nilai TKA: {prediksi:.0f}")
