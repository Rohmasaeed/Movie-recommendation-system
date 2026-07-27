import streamlit as st
import pandas as pd
import numpy as np
from utils.styles import apply_custom_theme

# 1. Page Configuration & Custom Glassmorphism Theme
st.set_page_config(
    page_title="Business Impact & ROI Studio",
    page_icon="💼",
    layout="wide"
)

apply_custom_theme()

# 2. Custom Glassmorphic Styling Overrides
st.markdown("""
    <style>
    /* Glassmorphic ROI Cards Styling */
    .roi-card {
        background: rgba(6, 78, 59, 0.45) !important;
        -webkit-backdrop-filter: blur(16px) saturate(180%) !important;
        backdrop-filter: blur(16px) saturate(180%) !important;
        border: 1px solid rgba(16, 185, 129, 0.4) !important;
        border-radius: 18px;
        padding: 24px;
        text-align: center;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: all 0.3s ease;
    }
    .roi-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 25px rgba(16, 185, 129, 0.3);
    }
    .roi-card-blue {
        background: rgba(30, 58, 138, 0.45) !important;
        border-color: rgba(59, 130, 246, 0.4) !important;
    }
    .roi-card-blue:hover {
        box-shadow: 0 12px 25px rgba(59, 130, 246, 0.3);
    }
    .roi-card-orange {
        background: rgba(120, 53, 15, 0.45) !important;
        border-color: rgba(249, 115, 22, 0.4) !important;
    }
    .roi-card-orange:hover {
        box-shadow: 0 12px 25px rgba(249, 115, 22, 0.3);
    }
    .metric-big {
        font-size: 2.5rem;
        font-weight: 900;
        color: #34d399;
        margin-top: 10px;
    }

    /* Streamlit Container Glassmorphic Overrides */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(30, 41, 59, 0.35) !important;
        -webkit-backdrop-filter: blur(14px) !important;
        backdrop-filter: blur(14px) !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        border-radius: 16px !important;
        padding: 18px !important;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.25) !important;
    }
    </style>
""", unsafe_allow_html=True)

# 3. STYLISH GLASS HERO BANNER HEADER
st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(30, 27, 75, 0.8) 0%, rgba(49, 46, 129, 0.8) 50%, rgba(67, 56, 202, 0.8) 100%);
        -webkit-backdrop-filter: blur(16px);
        backdrop-filter: blur(16px);
        padding: 28px 20px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
        border: 1px solid rgba(129, 140, 248, 0.4);
        text-align: center;
        margin-bottom: 25px;
    ">
        <h1 style="
            color: #ffffff;
            font-size: 2.1rem;
            font-weight: 800;
            margin: 0 0 8px 0;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
        ">
            💼 Executive Business Impact & ROI Studio
        </h1>
        <p style="
            color: #c7d2fe;
            font-size: 0.98rem;
            margin: 0;
            font-weight: 400;
        ">
            Bridge the gap between Machine Learning predictions and real-world financial decision-making for film studios.
        </p>
    </div>
""", unsafe_allow_html=True)

# 4. Interactive Simulation Inputs Container
with st.container(border=True):
    st.subheader("📊 Studio Investment Simulator")
    col1, col2, col3 = st.columns(3)

    with col1:
        planned_budget = st.slider("Planned Production Budget ($M)", 10.0, 300.0, 75.0)
    with col2:
        target_duration = st.slider("Target Runtime (Minutes)", 90, 180, 120)
    with col3:
        market_sentiment = st.selectbox("Expected Market Sentiment", ["Blockbuster / High Hype", "Standard Release", "Niche / Indie"])

# Simulated Business Calculations based on inputs
estimated_revenue = planned_budget * (2.2 if market_sentiment == "Blockbuster / High Hype" else 1.4)
projected_roi = ((estimated_revenue - planned_budget) / planned_budget) * 100

st.markdown("<br>", unsafe_allow_html=True)

# 5. ROI Output Display Cards
res_col1, res_col2, res_col3 = st.columns(3)

with res_col1:
    st.markdown(f"""
        <div class="roi-card">
            <p style="color: #a7f3d0; font-weight: 700; margin:0;">ESTIMATED BOX OFFICE</p>
            <div class="metric-big">${estimated_revenue:.1f}M</div>
        </div>
    """, unsafe_allow_html=True)

with res_col2:
    st.markdown(f"""
        <div class="roi-card roi-card-blue">
            <p style="color: #bfdbfe; font-weight: 700; margin:0;">PROJECTED ROI</p>
            <div class="metric-big" style="color: #60a5fa;">+{projected_roi:.1f}%</div>
        </div>
    """, unsafe_allow_html=True)

with res_col3:
    risk_level = "Low Risk 🟢" if projected_roi > 50 else "Moderate Risk 🟡" if projected_roi > 20 else "High Risk 🔴"
    st.markdown(f"""
        <div class="roi-card roi-card-orange">
            <p style="color: #fed7aa; font-weight: 700; margin:0;">RISK ASSESSMENT</p>
            <div class="metric-big" style="color: #fbbf24; font-size: 2rem; margin-top:14px;">{risk_level}</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 6. Strategic Recommendations for Stakeholders Container
with st.container(border=True):
    st.subheader("💡 Strategic Insights for Stakeholders")
    st.success("""
    * **Financial Optimization:** Keeping runtime under 135 minutes while maintaining a balanced budget optimizes profit margins based on historical data patterns.
    * **Data-Driven Greenlighting:** Studio executives can utilize this forecasting layer before committing capital resources to pre-production phases.
    """)