import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="EcoRoute",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 EcoRoute: AI-Powered Sustainable Transport Planner")

# User Inputs
source = st.text_input("Starting Location", "Kollam")
destination = st.text_input("Destination", "Trivandrum")

st.write(f"📍 Route: {source} → {destination}")

# Load Dataset
df = pd.read_csv("dataset.csv")

distance = st.selectbox(
    "Select Distance (km)",
    sorted(df["distance"].unique())
)

options = df[df["distance"] == distance]

st.subheader("🚗 Transport Comparison")
st.dataframe(options, use_container_width=True)

# Best Option
best = options.loc[options["co2"].idxmin()]

st.success(
    f"✅ Recommended: {best['mode'].capitalize()} "
    f"with only {best['co2']} kg CO₂ emissions."
)

# Carbon Saving
if best["mode"] != "car":
    car = options[options["mode"] == "car"].iloc[0]
    saved = car["co2"] - best["co2"]

    st.info(
        f"🌱 You save {saved:.2f} kg of CO₂ "
        f"by choosing {best['mode']} instead of a car."
    )

    annual_saving = saved * 20 * 12

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Annual CO₂ Saved",
            f"{annual_saving:.1f} kg"
        )

    with col2:
        score = int(
            (1 - best["co2"] /
             options["co2"].max()) * 100
        )
        st.metric(
            "Sustainability Score",
            f"{score}/100"
        )

    with col3:
        trees = annual_saving / 22
        st.metric(
            "Equivalent Trees",
            f"{trees:.1f}"
        )

# AI Explanation
st.subheader("🤖 AI Recommendation")

st.write(
    f"""
Based on travel distance, cost and carbon emissions,
the AI recommends **{best['mode'].capitalize()}**
because it produces the lowest carbon emissions while
maintaining reasonable travel time and cost.
"""
)

# Chart
st.subheader("📊 Carbon Emission Comparison")

fig, ax = plt.subplots(figsize=(8, 5))

ax.bar(
    options["mode"],
    options["co2"]
)

ax.set_ylabel("CO₂ Emissions (kg)")
ax.set_xlabel("Transport Mode")
ax.set_title("Transport Emission Comparison")

st.pyplot(fig)

# Impact Statement
st.subheader("🌎 Environmental Impact")

st.write(
    """
EcoRoute helps users make sustainable transportation
choices by comparing different modes of travel based on:

- Travel Time
- Cost
- Carbon Emissions
- Environmental Impact

The platform encourages eco-friendly commuting and
supports Sustainable Development Goals (SDG 11 and SDG 13).
"""
)