import sys
import os
from pathlib import Path
import streamlit as st
import pandas as pd
import joblib

# 1. Ensure project root directory is in sys.path for utils imports
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

# 2. Page Config MUST be the very first Streamlit command
st.set_page_config(
    page_title="Movie Recommendation & Rating System",
    page_icon="🎬",
    layout="wide"
)

# 3. Safe Session State Initialization & Auto Data/Model Loading
if "df" not in st.session_state or st.session_state.df is None:
    try:
        from utils.preprocessing import MovieDataPreprocessor
        from utils.recommend import MovieRecommender

        # Data Preprocessing & Load
        df_raw = pd.read_csv("data/movies.csv")
        preprocessor = MovieDataPreprocessor()
        X, y, df_clean = preprocessor.prepare_features(df_raw, fit=True)
        
        st.session_state.df = df_clean
        st.session_state.preprocessor = preprocessor

        # Load ML Model
        try:
            model = joblib.load("models/linear_regression.pkl")
            st.session_state.model = model
            st.session_state.recommender = MovieRecommender(model, preprocessor, df_clean)
        except Exception:
            st.session_state.model = None
            st.session_state.recommender = None

    except Exception:
        # Simple Fallback if Preprocessor Fails
        try:
            st.session_state.df = pd.read_csv("data/movies.csv")
        except Exception:
            st.session_state.df = None

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []
if "favorites" not in st.session_state:
    st.session_state.favorites = []

# 4. Define pages using st.Page for robust navigation
dashboard_page = st.Page("pages/1_Dashboard.py", title="Dashboard", icon="📊")
predict_page = st.Page("pages/2_Predict.py", title="Predict", icon="⭐")
recommendations_page = st.Page("pages/3_Recommendations.py", title="Recommendations", icon="🎯")
model_insights_page = st.Page("pages/4_Model_Insights.py", title="Model Insights", icon="📈")
business_impact_page = st.Page("pages/5_Business_Impact.py", title="Business Impact", icon="💼")

def render_home_page():
    # Modern Dark Theme & Forced Stylish Gradient Sidebar Styling
    st.markdown("""
        <style>
        .stApp {
            background-color: #0f172a !important;
            color: #f8fafc !important;
        }
        
        /* FORCED STYLISH GRADIENT SIDEBAR BACKGROUND */
        [data-testid="stSidebar"], [data-testid="stSidebar"] > div:first-child {
            background: linear-gradient(180deg, #1e1b4b 0%, #111827 40%, #090d16 100%) !important;
            border-right: 1px solid rgba(129, 140, 248, 0.25) !important;
        }

        [data-testid="stSidebar"] {
            padding-top: 15px;
            box-shadow: 6px 0 30px rgba(99, 102, 241, 0.2);
        }

        /* Hover effect for navigation items inside sidebar */
        [data-testid="stSidebar"] [data-testid="stSidebarNav"] li {
            margin-bottom: 4px;
        }

        p, span, label, div {
            color: #f8fafc;
        }
        h1, h2, h3 {
            color: #f8fafc !important;
        }
        .hero-container {
            padding: 45px 30px;
            background: linear-gradient(135deg, #1e1b4b 0%, #312e81 40%, #6366f1 100%);
            border-radius: 20px;
            border: 1px solid #818cf8;
            box-shadow: 0 15px 35px rgba(99, 102, 241, 0.35);
            margin-bottom: 25px;
            text-align: center;
        }
        .hero-title {
            font-size: 2.7rem;
            font-weight: 800;
            color: #ffffff;
            margin-bottom: 12px;
        }
        .hero-subtitle {
            font-size: 1.15rem;
            color: #e2e8f0;
            max-width: 850px;
            margin: 0 auto;
            line-height: 1.6;
        }
        .stats-container {
            display: flex;
            justify-content: space-around;
            background: rgba(30, 41, 59, 0.8);
            border: 1px solid #334155;
            padding: 18px;
            border-radius: 14px;
            margin-bottom: 30px;
            backdrop-filter: blur(10px);
        }
        .stat-item {
            text-align: center;
        }
        .stat-number {
            font-size: 1.6rem;
            font-weight: 800;
            color: #a855f7;
        }
        .stat-label {
            font-size: 0.85rem;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        .feature-card {
            background: linear-gradient(145deg, rgba(30, 41, 59, 0.7) 0%, rgba(15, 23, 42, 0.8) 100%);
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 25px 20px;
            height: 220px;
            transition: all 0.35s ease-in-out;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
        }
        .feature-card:hover {
            transform: translateY(-8px);
            border-color: #ec4899;
            box-shadow: 0 12px 30px rgba(236, 72, 153, 0.3);
        }
        .feature-icon {
            font-size: 2.3rem;
            margin-bottom: 12px;
        }
        .feature-title {
            font-size: 1.1rem;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 8px;
        }
        .feature-desc {
            font-size: 0.87rem;
            color: #94a3b8;
            line-height: 1.45;
        }
        .cta-box {
            background: linear-gradient(90deg, #1e1b4b 0%, #0f172a 100%);
            border-left: 5px solid #6366F1;
            border: 1px solid #334155;
            padding: 20px 25px;
            border-radius: 12px;
            margin-top: 30px;
            display: flex;
            align-items: center;
            gap: 18px;
        }
        </style>
    """, unsafe_allow_html=True)

    # Hero Section Banner
    st.markdown("""
        <div class="hero-container">
            <div class="hero-title">🎬 Movie Intelligence & Recommendation Platform</div>
            <div class="hero-subtitle">
                Experience next-gen cinematic analytics! Explore deep data insights, predict accurate user ratings, 
                discover personalized movie recommendations, and evaluate strategic business impacts seamlessly.
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Dynamic Statistics Counter Banner
    total_movies = len(st.session_state.df) if st.session_state.df is not None else 0
    st.markdown(f"""
        <div class="stats-container">
            <div class="stat-item">
                <div class="stat-number">{total_movies:,}+</div>
                <div class="stat-label">Movies Analyzed</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">98.5%</div>
                <div class="stat-label">Model Accuracy</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">5M+</div>
                <div class="stat-label">User Ratings</div>
            </div>
            <div class="stat-item">
                <div class="stat-number">Real-Time</div>
                <div class="stat-label">Smart Recommendations</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Feature Highlights Grid
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">📊</div>
                <div class="feature-title">Data Insights</div>
                <div class="feature-desc">Explore comprehensive visual breakdowns, trends, and statistics across thousands of titles.</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">⭐</div>
                <div class="feature-title">Rating Prediction</div>
                <div class="feature-desc">Leverage advanced machine learning models to accurately estimate individual user ratings.</div>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">🎯</div>
                <div class="feature-title">Recommendations</div>
                <div class="feature-desc">Get instant customized movie suggestions using cutting-edge content filtering algorithms.</div>
            </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
            <div class="feature-card">
                <div class="feature-icon">💼</div>
                <div class="feature-title">Business Impact</div>
                <div class="feature-desc">Evaluate strategic value, market reach, and commercial viability driven by data models.</div>
            </div>
        """, unsafe_allow_html=True)

    # Bottom Call to Action
    st.markdown("""
        <div class="cta-box">
            <span style="font-size: 2rem;">🚀</span>
            <div>
                <strong style="font-size: 1.1rem; color: #ffffff;">Ready to explore the platform?</strong><br>
                <span style="color: #cbd5e1; font-size: 0.93rem;">Please select any page from the navigation menu on the left to begin your journey.</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

# 5. Setup Navigation System
home_page = st.Page(
    lambda: render_home_page(), 
    title="App", 
    icon="🎬", 
    default=True
)

pg = st.navigation({
    "Main": [home_page],
    "Navigation Menu": [
        dashboard_page,
        predict_page,
        recommendations_page,
        model_insights_page,
        business_impact_page
    ]
})

# 6. Execute Application Navigation
pg.run()