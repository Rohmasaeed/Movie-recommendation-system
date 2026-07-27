import streamlit as st
import pandas as pd
import joblib
import os
from utils.styles import apply_custom_theme

# 1. Page Config & Custom Theme Apply
st.set_page_config(page_title="Predict", page_icon="⭐", layout="wide")
apply_custom_theme()

# Custom Glassmorphic Styling Overrides for Predict Page
st.markdown("""
<style>
/* Glass Hero Banner Header */
.predict-header {
    background: linear-gradient(135deg, rgba(30, 27, 75, 0.8) 0%, rgba(49, 46, 129, 0.8) 50%, rgba(67, 56, 202, 0.8) 100%);
    -webkit-backdrop-filter: blur(16px);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(129, 140, 248, 0.4);
    border-radius: 20px;
    padding: 30px;
    text-align: center;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    margin-bottom: 25px;
}
.predict-header h2 {
    color: #ffffff;
    font-size: 2.2rem;
    font-weight: 800;
    margin-bottom: 8px;
}
.predict-header p {
    color: #cbd5e1;
    font-size: 1rem;
}

/* Glass Prediction Output Card */
.prediction-card {
    background: rgba(30, 41, 59, 0.45) !important;
    -webkit-backdrop-filter: blur(20px) saturate(180%) !important;
    backdrop-filter: blur(20px) saturate(180%) !important;
    border: 1px solid rgba(129, 140, 248, 0.5) !important;
    border-radius: 20px;
    padding: 30px;
    text-align: center;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.4);
    margin-top: 25px;
}
.score-badge {
    font-size: 3.5rem;
    font-weight: 900;
    color: #38bdf8;
    margin: 10px 0;
    text-shadow: 0 0 20px rgba(56, 189, 248, 0.4);
}

/* Glass Tag Badges */
.movie-meta-tag {
    background: rgba(255, 255, 255, 0.08);
    -webkit-backdrop-filter: blur(10px);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.12);
    padding: 8px 16px;
    border-radius: 20px;
    font-size: 0.88rem;
    color: #cbd5e1;
    display: inline-block;
    margin: 4px;
}
</style>
""", unsafe_allow_html=True)

# 2. Hero Header
st.markdown("""
<div class="predict-header">
    <h2>🎯 Instant Movie Rating Predictor</h2>
    <p>Select any movie from the dropdown to automatically auto-fill its features & predict rating.</p>
</div>
""", unsafe_allow_html=True)

# 3. Robust Initialization Function
def get_model_and_preprocessor():
    model = st.session_state.get("model")
    preprocessor = st.session_state.get("preprocessor")
    df = st.session_state.get("df")

    if df is None and os.path.exists("data/movies.csv"):
        try:
            df = pd.read_csv("data/movies.csv")
            st.session_state.df = df
        except Exception:
            df = None

    if model is None and os.path.exists("models/linear_regression.pkl"):
        try:
            model = joblib.load("models/linear_regression.pkl")
            st.session_state.model = model
        except Exception:
            model = None

    if preprocessor is None and df is not None:
        try:
            from utils.preprocessing import MovieDataPreprocessor
            preprocessor = MovieDataPreprocessor()
            _, _, df_clean = preprocessor.prepare_features(df, fit=True)
            st.session_state.preprocessor = preprocessor
            st.session_state.df = df_clean
        except Exception:
            preprocessor = None

    return model, preprocessor, df

model, preprocessor, df = get_model_and_preprocessor()

# Check availability
if model is None or preprocessor is None or df is None:
    st.warning("⚠️ Model or Dataset needs initialization.")
    if st.button("🚀 Auto-Initialize Predictor"):
        try:
            from utils.preprocessing import MovieDataPreprocessor
            from sklearn.linear_model import LinearRegression
            
            df_raw = pd.read_csv("data/movies.csv")
            preprocessor = MovieDataPreprocessor()
            X, y, df_clean = preprocessor.prepare_features(df_raw, fit=True)
            
            model = LinearRegression()
            model.fit(X, y)
            
            st.session_state.model = model
            st.session_state.preprocessor = preprocessor
            st.session_state.df = df_clean
            
            os.makedirs("models", exist_ok=True)
            joblib.dump(model, "models/linear_regression.pkl")
            st.success("✅ Predictor Ready!")
            st.rerun()
        except Exception as e:
            st.error(f"Failed to initialize: {e}")
    st.stop()

# 4. Movie Dropdown UI
movie_titles = sorted(df["title"].dropna().unique().tolist())
selected_movie = st.selectbox("🎬 Search / Choose a Movie:", movie_titles)

if selected_movie:
    movie_row = df[df["title"] == selected_movie].iloc[0]
    
    # Defaults and Safe Fallbacks
    duration = float(movie_row.get("duration", 120)) if pd.notnull(movie_row.get("duration")) else 120.0
    release_year = int(movie_row.get("release_year", 2020)) if pd.notnull(movie_row.get("release_year")) else 2020
    language = str(movie_row.get("language", "English")) if pd.notnull(movie_row.get("language")) else "English"
    budget = float(movie_row.get("budget", 10000000)) if pd.notnull(movie_row.get("budget")) else 10000000.0
    revenue = float(movie_row.get("revenue", movie_row.get("gross", 0))) if pd.notnull(movie_row.get("revenue", movie_row.get("gross", None))) else 0.0
    popularity = float(movie_row.get("popularity", 50.0)) if pd.notnull(movie_row.get("popularity")) else 50.0
    actor_1_likes = float(movie_row.get("actor_1_facebook_likes", 5000)) if pd.notnull(movie_row.get("actor_1_facebook_likes")) else 5000.0
    cast_likes = float(movie_row.get("cast_total_facebook_likes", 15000)) if pd.notnull(movie_row.get("cast_total_facebook_likes")) else 15000.0
    genres = str(movie_row.get("genres", "Drama")) if pd.notnull(movie_row.get("genres")) else "Drama"
    country = str(movie_row.get("country", "USA")) if pd.notnull(movie_row.get("country")) else "USA"

    # Display Auto-Filled Metadata Chips
    st.markdown(f"""
    <div style="margin-top: 10px; margin-bottom: 20px;">
        <span class="movie-meta-tag">📅 Year: {release_year}</span>
        <span class="movie-meta-tag">⏱️ Duration: {int(duration)} min</span>
        <span class="movie-meta-tag">🗣️ Lang: {language}</span>
        <span class="movie-meta-tag">🏷️ Genre: {genres.split('|')[0]}</span>
        <span class="movie-meta-tag">💰 Budget: ${budget:,.0f}</span>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🔮 Predict IMDb Score", use_container_width=True):
        input_dict = movie_row.to_dict()
        
        input_dict.update({
            "title": selected_movie,
            "duration": duration,
            "release_year": release_year,
            "language": language,
            "budget": budget,
            "revenue": revenue,
            "gross": revenue,
            "popularity": popularity,
            "actor_1_facebook_likes": actor_1_likes,
            "cast_total_facebook_likes": cast_likes,
            "country": country,
            "genres": genres,
            "imdb_score": 5.0
        })

        raw_input = pd.DataFrame([input_dict])

        try:
            clean_input = preprocessor.clean_data(raw_input)
            features, _, _ = preprocessor.prepare_features(clean_input, fit=False)
            
            predicted_score = model.predict(features)[0]
            predicted_score = max(1.0, min(10.0, round(float(predicted_score), 2)))
            
            stars = "⭐" * int(round(predicted_score / 2))
            actual_score = movie_row.get("imdb_score", None)
            
            actual_html = f"<div style='color:#94a3b8; font-size:0.95rem; margin-top:10px;'>Actual IMDb Score in Dataset: <b>{actual_score}</b></div>" if pd.notnull(actual_score) else ""

            st.markdown(f"""
            <div class="prediction-card">
                <h3 style="margin:0; color:#cbd5e1; font-weight: 700;">Predicted IMDb Rating</h3>
                <div class="score-badge">{predicted_score} <span style="font-size: 2rem; color: #94a3b8;">/ 10</span></div>
                <div style="font-size: 1.5rem;">{stars}</div>
                <p style="color:#cbd5e1; margin-top:12px; font-size:1.1rem;">
                    Movie: <b>{selected_movie}</b>
                </p>
                {actual_html}
            </div>
            """, unsafe_allow_html=True)

        except Exception as e:
            st.error(f"⚠️ Prediction error: {str(e)}")