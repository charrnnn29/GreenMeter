import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------
# Dummy reference dataset
# --------------------------
model_data = {
    "GPT-2": {"water_l": 500000, "co2_kg": 85},
    "BERT": {"water_l": 75000, "co2_kg": 20},
    "ResNet": {"water_l": 30000, "co2_kg": 5},
    "Custom": {"water_l": 100000, "co2_kg": 15},
}

region_factors = {
    "US (Cool)": 0.9,
    "India (Hot)": 1.3,
    "Europe (Moderate)": 1.0,
    "Japan (Humid)": 1.1,
}

hardware_factors = {
    "GPU": 1.0,
    "TPU": 0.8,
    "CPU": 1.5,
}

# --------------------------
# Streamlit UI
# --------------------------
st.set_page_config(page_title="🌱 GreenMeter Dashboard", layout="wide")
st.title("🌿 GreenMeter: Environmental Impact Dashboard for AI Model Training")

with st.sidebar:
    st.header("Model Configuration")
    model_type = st.selectbox("Model Type", list(model_data.keys()))
    training_hours = st.number_input("Training Time (hours)", 1, 1000, 10)
    hardware = st.selectbox("Hardware Used", list(hardware_factors.keys()))
    region = st.selectbox("Data Center Region", list(region_factors.keys()))
    pretrained = st.checkbox("Using Pre-trained Model?")
    retraining = st.checkbox("Avoid Unnecessary Retraining?")

# --------------------------
# Calculations
# --------------------------
base = model_data[model_type]
water = base["water_l"] * region_factors[region] * hardware_factors[hardware] * (training_hours / 10)
co2 = base["co2_kg"] * region_factors[region] * hardware_factors[hardware] * (training_hours / 10)
cooling_cost = water * 0.002  # simple cost estimate

# Gamification logic
score = 100
if pretrained:
    score += 20
if retraining:
    score += 10
if region_factors[region] < 1:
    score += 10
if hardware == "TPU":
    score += 10

# Badge logic
if score >= 130:
    badge = "🏅 Gold - Green Hero"
elif score >= 115:
    badge = "🥈 Silver - Eco Innovator"
else:
    badge = "🥉 Bronze - Conscious Coder"

# --------------------------
# Output Display
# --------------------------
col1, col2 = st.columns(2)
with col1:
    st.subheader("🌍 Environmental Impact Estimates")
    st.metric("💧 Water Usage (liters)", f"{water:,.0f}")
    st.metric("🌫️ CO₂ Emissions (kg)", f"{co2:,.1f}")
    st.metric("💰 Cooling Cost ($)", f"{cooling_cost:,.2f}")

with col2:
    st.subheader("🎮 Gamification Summary")
    st.progress(min(score, 150) / 150)
    st.write(f"*Green Score:* {score}/150")
    st.success(f"Your Badge: {badge}")

# Visualization
st.divider()
st.subheader("📊 Impact Breakdown Visualization")
df = pd.DataFrame({
    "Metric": ["Water (L)", "CO₂ (kg)", "Cooling Cost ($)"],
    "Value": [water, co2, cooling_cost]
})
fig = px.bar(df, x="Metric", y="Value", color="Metric", text="Value", title="Environmental Impact Overview")
st.plotly_chart(fig, use_container_width=True)

# Tips
st.info("💡 Tip: Use pre-trained models, train in cooler regions, and avoid retraining to improve your Green Score!")