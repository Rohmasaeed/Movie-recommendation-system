import streamlit as st
import pandas as pd
import joblib
from utils.visualizations import *
from utils.styles import apply_custom_theme

# 1. Page Configuration & Custom Glassmorphism Theme
st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
apply_custom_theme()

# Custom Glassmorphic Overrides for Dashboard Specific Components
st.markdown("""
<style>
/* Glassmorphic KPI Cards Overlay */
.kpi-card {
    background: rgba(30, 41, 59, 0.45) !important;
    -webkit-backdrop-filter: blur(16px) saturate(180%) !important;
    backdrop-filter: blur(16px) saturate(180%) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 16px;
    padding: 22px 15px;
    text-align: center;
    transition: all 0.3s ease;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
}
.kpi-card:hover {
    border-color: #818cf8 !important;
    transform: translateY(-4px);
    box-shadow: 0 12px 25px rgba(99, 102, 241, 0.25);
}
.kpi-icon {
    font-size: 2.2rem;
    margin-bottom: 6px;
}
.kpi-val {
    font-size: 1.85rem;
    font-weight: 800;
    color: #ffffff;
}
.kpi-lbl {
    font-size: 0.85rem;
    color: #cbd5e1;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Make Streamlit Container Cards Glassmorphic */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(30, 41, 59, 0.35) !important;
    -webkit-backdrop-filter: blur(14px) !important;
    backdrop-filter: blur(14px) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 16px !important;
    padding: 15px !important;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.25) !important;
}

/* Glass Tabs Styling */
button[data-baseweb="tab"] {
    background: transparent !important;
    color: #cbd5e1 !important;
    font-weight: 600 !important;
}
button[aria-selected="true"] {
    color: #818cf8 !important;
    border-bottom-color: #818cf8 !important;
}
</style>
""", unsafe_allow_html=True)

# 2. Safe Dataset & Recommender Retrieval
if "df" not in st.session_state or st.session_state.df is None:
    try:
        from utils.preprocessing import MovieDataPreprocessor
        df_raw = pd.read_csv("data/movies.csv")
        preprocessor = MovieDataPreprocessor()
        _, _, df_clean = preprocessor.prepare_features(df_raw, fit=True)
        st.session_state.df = df_clean
        st.session_state.preprocessor = preprocessor
    except Exception:
        try:
            st.session_state.df = pd.read_csv("data/movies.csv")
        except Exception:
            st.error("⚠️ Dataset could not be loaded. Please check if 'data/movies.csv' exists.")
            st.stop()

# Recommender Auto-Init Check
if "recommender" not in st.session_state or st.session_state.recommender is None:
    try:
        from utils.recommend import MovieRecommender
        if "model" not in st.session_state or st.session_state.model is None:
            try:
                st.session_state.model = joblib.load("models/linear_regression.pkl")
            except Exception:
                st.session_state.model = None

        if st.session_state.df is not None:
            st.session_state.recommender = MovieRecommender(
                st.session_state.model,
                st.session_state.get("preprocessor"),
                st.session_state.df
            )
    except Exception:
        st.session_state.recommender = None

df = st.session_state.df

# 3. Premium Hero Banner
st.markdown("""
<div style="
    background: linear-gradient(135deg, rgba(30, 27, 75, 0.8) 0%, rgba(49, 46, 129, 0.8) 50%, rgba(67, 56, 202, 0.8) 100%);
    -webkit-backdrop-filter: blur(16px);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(129, 140, 248, 0.4);
    border-radius: 20px;
    padding: 30px 25px;
    text-align: center;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.5);
    margin-bottom: 25px;
">
    <div style="font-size: 2.2rem; font-weight: 800; color: #ffffff; margin-bottom: 8px;">
        🎬 Movie Intelligence & Analytics Dashboard
    </div>
    <div style="font-size: 1rem; color: #c7d2fe; max-width: 800px; margin: 0 auto; line-height: 1.5;">
        Explore cinematic dataset distributions, analyze popularity metrics, genre breakdowns, and trending title insights.
    </div>
</div>
""", unsafe_allow_html=True)

# 4. KPI Top Metrics Cards
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">🎥</div>
        <div class="kpi-val">{len(df):,}</div>
        <div class="kpi-lbl">Total Movies</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    countries_count = df['country'].nunique() if 'country' in df.columns else "N/A"
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">🌍</div>
        <div class="kpi-val">{countries_count}</div>
        <div class="kpi-lbl">Countries</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    genres_count = len([c for c in df.columns if c.startswith("genre_")])
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">🏷️</div>
        <div class="kpi-val">{genres_count if genres_count > 0 else 'N/A'}</div>
        <div class="kpi-lbl">Genres</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    rating_col = "imdb_score" if "imdb_score" in df.columns else "vote_average" if "vote_average" in df.columns else None
    avg_rating = df[rating_col].mean() if rating_col else 0.0
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">⭐</div>
        <div class="kpi-val">{avg_rating:.2f}</div>
        <div class="kpi-lbl">Avg Rating</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 5. Main Dashboard Navigation Tabs
tab1, tab2, tab3 = st.tabs(["📊 Overview", "🎭 Genres", "🗺️ Geography"])

with tab1:
    col_left, col_right = st.columns(2)
    with col_left:
        with st.container(border=True):
            st.subheader("Release Year Distribution")
            fig = plot_release_years(df)
            st.plotly_chart(fig, use_container_width=True)

        with st.container(border=True):
            st.subheader("Rating vs Duration")
            fig = plot_rating_vs_duration(df)
            st.plotly_chart(fig, use_container_width=True)

    with col_right:
        with st.container(border=True):
            st.subheader("Correlation Matrix")
            fig = plot_correlation_heatmap(df)
            st.plotly_chart(fig, use_container_width=True)

        with st.container(border=True):
            st.subheader("Movies by Category")
            fig = plot_treemap_categories(df)
            st.plotly_chart(fig, use_container_width=True)

with tab2:
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            st.subheader("Genre Distribution")
            fig = plot_genre_distribution(df)
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        with st.container(border=True):
            st.subheader("Country to Genre Sunburst")
            fig = plot_sunburst_country_genre(df)
            st.plotly_chart(fig, use_container_width=True)

    with st.container(border=True):
        st.subheader("Genre Performance Metrics")
        if st.session_state.recommender is not None:
            try:
                genre_insights = st.session_state.recommender.get_genre_insights()
                st.dataframe(
                    genre_insights.style.background_gradient(subset=["avg_rating"], cmap="RdYlGn"),
                    use_container_width=True
                )
            except Exception:
                st.warning("⚠️ Could not generate genre insights with current dataset.")
        else:
            st.warning("⚠️ Recommendation engine is currently initializing or model file is missing.")

with tab3:
    col1, col2 = st.columns(2)
    with col1:
        with st.container(border=True):
            st.subheader("Top Countries")
            fig = plot_top_countries(df, top_n=12)
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        with st.container(border=True):
            st.subheader("Country Statistics")
            if "country" in df.columns and rating_col in df.columns:
                country_stats = df.groupby("country").agg({
                    rating_col: "mean", "title": "count", "popularity": "mean"
                }).round(2).sort_values("title", ascending=False).head(15)
                country_stats.columns = ["Avg Rating", "Movie Count", "Avg Popularity"]
                st.dataframe(country_stats, use_container_width=True)
            else:
                st.info("Country statistics data unavailable.")

# 6. Trending Movies Grid Section
st.markdown("<br>", unsafe_allow_html=True)
with st.container(border=True):
    st.subheader("🔥 Trending Movies")

    if st.session_state.recommender is not None:
        try:
            trending = st.session_state.recommender.get_trending(n=6)
            cols = st.columns(6)
            for idx, (_, movie) in enumerate(trending.iterrows()):
                with cols[idx]:
                    score = movie.get("imdb_score", movie.get("vote_average", 0))
                    stars = "⭐" * max(1, int(score / 2))
                    genre_text = movie["genres"].split("|")[0] if "genres" in movie and isinstance(movie["genres"], str) else "Movie"
                    st.markdown(f"""
                    <div style="
                        background: rgba(255, 255, 255, 0.04); 
                        border-radius: 12px; 
                        padding: 14px; 
                        border: 1px solid rgba(255, 255, 255, 0.1); 
                        text-align: center; 
                        height: 100%;
                        -webkit-backdrop-filter: blur(8px);
                        backdrop-filter: blur(8px);
                    ">
                        <div style="font-size: 1.8rem; margin-bottom: 6px;">🍿</div>
                        <div style="font-weight: 600; font-size: 0.88rem; margin-bottom: 4px; 
                                    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="{movie['title']}">
                            {movie["title"]}
                        </div>
                        <div style="color: #94a3b8; font-size: 0.75rem;">
                            {genre_text} • {movie.get('release_year', '')}
                        </div>
                        <div style="margin-top: 8px; font-size: 0.82rem; color: #f59e0b;">
                            {score} {stars}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
        except Exception:
            st.info("Trending movies currently unavailable.")
    else:
        st.info("Trending movies section will load once recommender engine initializes.")