import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from streamlit_lottie import st_lottie
import requests

# 1. Page Configuration
st.set_page_config(page_title="Immunoplay 3D Dashboard", page_icon="🛡️", layout="wide")

# Safe Loader for Animations
def load_lottieurl(url):
    try:
        r = requests.get(url, timeout=5)
        return r.json() if r.status_code == 200 else None
    except: return None

healthy_anim = load_lottieurl("https://lottie.host/9f6540c4-0026-470a-853f-760773f32422/6J9UshkI1y.json")
stressed_anim = load_lottieurl("https://lottie.host/8e833f99-f54c-474c-8507-6f02246797a7/p8T4Q3D0mD.json")

st.title("🛡️ Immunoplay: Full Bio-Resilience System")

# 2. Sidebar - Inputs & Availability
st.sidebar.header("📊 Your Daily Metrics")
sleep = st.sidebar.slider("Sleep Hours", 0, 12, 8)
stress = st.sidebar.slider("Stress Level (1-10)", 1, 10, 5)
exercise = st.sidebar.slider("Exercise (Mins)", 0, 120, 30)

st.sidebar.header("🛒 Resource Check")
has_veggies = st.sidebar.checkbox("Fresh Veggies/Fruits?")
has_protein = st.sidebar.checkbox("Protein (Eggs/Lentils)?")
has_mat = st.sidebar.checkbox("Yoga Space/Mat?")

# 3. Calculation Engine
score = (sleep * 10) - (stress * 5) + (exercise * 0.2)
final_score = max(0, min(100, round(score)))

# 4. Display Avatars & Live Metrics
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("👤 Your Bio-Avatar")
    if final_score > 70:
        if healthy_anim: st_lottie(healthy_anim, height=250)
        else: st.write("# 🤴")
        st.success(f"Immune Resilience: {final_score}%")
    else:
        if stressed_anim: st_lottie(stressed_anim, height=250)
        else: st.write("# 🧟")
        st.warning(f"Immune Resilience: {final_score}%")

with col2:
    st.subheader("📈 Real-time Impact Analysis")
    # Generating the graph inside the app
    fig, ax1 = plt.subplots(figsize=(5, 3))
    ax1.bar(["Sleep", "Stress"], [sleep, stress], color=['#4CAF50', '#FF5252'])
    ax1.set_ylabel('Level')
    
    # Second axis for Exercise
    ax2 = ax1.twinx()
    ax2.plot(["Sleep", "Stress"], [exercise, exercise], color='blue', marker='o', label='Exercise')
    ax2.set_ylabel('Exercise (Mins)', color='blue')
    
    plt.title("Current Factor Comparison")
    st.pyplot(fig)

# 5. Diet & Yoga Protocols
st.write("---")
d_col, y_col = st.columns(2)

with d_col:
    st.subheader("🥗 Specialized Diet Plan")
    if not has_veggies:
        st.error("⚠️ **Micronutrient Gap:** Buy Spinach/Amla (Vitamin C) for Phagocytes.")
    else:
        st.info("✅ **Intake:** 200g Greens. Sulforaphane supports liver detox.")
    
    if not has_protein:
        st.error("⚠️ **Antibody Gap:** Add lentils/eggs for Immunoglobulin synthesis.")
    else:
        st.info("✅ **Intake:** 1.2g/kg protein for cell repair.")

with y_col:
    st.subheader("🧘 Zen Protocol")
    if st.button("Show Exercises"):
        if final_score < 50:
            st.write("- **Balasana (Child's Pose)**: 5 mins")
            st.write("- **Savasana**: Deep relaxation")
        else:
            st.write("- **Surya Namaskar**: 5 rounds")
            st.write("- **Vrikshasana**: Balance & focus")