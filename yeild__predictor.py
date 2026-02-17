
import streamlit as st
import numpy as np
import pandas as pd
# Later: from qiskit_machine_learning.algorithms import VQC  # Your model

st.title("🌾 QML Crop Yield Predictor")
st.markdown("Enter farm data for quantum-enhanced yield forecast.")

# Inputs (farmer-friendly sliders)
col1, col2 = st.columns(2)
with col1:
    rainfall = st.slider("Rainfall (mm)", 0, 2000, 800)
    temp = st.slider("Avg Temp (°C)", 20, 40, 28)
with col2:
    soil_ph = st.slider("Soil pH", 4.0, 9.0, 6.5)
    fertilizer = st.slider("Fertilizer (kg/ha)", 0, 300, 150)

crop = st.selectbox("Crop", ["Rice", "Maize", "Wheat"])  # Andhra focus

if st.button("🚀 Predict with QML", type="primary"):
    # Mock QML prediction (replace with: prediction = vqc.predict([[features]])
    features = np.array([[rainfall, temp, soil_ph, fertilizer]])
    # Simulate hybrid QML output
    yield_kg_ha = 4500 + (rainfall * 2.5) - (temp * 50) + (fertilizer * 8) + np.random.randint(-200, 200)
    
    st.success(f"**Predicted Yield: {yield_kg_ha:.0f} kg/ha** 🎉")
    st.metric("Improvement over Avg", f"+{int((yield_kg_ha-4000)/4000*100)}%", delta="+12%")
    
    # Chart
    st.subheader("Yield Factors")
    df = pd.DataFrame({
        'Factor': ['Rainfall', 'Temp', 'pH', 'Fertilizer'],
        'Impact': [rainfall/10, -temp/2, soil_ph*100, fertilizer/5]
    })
    st.bar_chart(df.set_index('Factor'))

# Sidebar: Info
with st.sidebar:
    st.info("**Next:** Train VQC on Kaggle data, load model=joblib.load('vqc.pkl')")
    st.code("pip install joblib plotly", language="bash")
