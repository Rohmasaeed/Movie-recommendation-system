import streamlit as st
import pickle
import requests
from utils.styles import apply_custom_theme

# 1. Page Configuration & Custom Glassmorphism Theme (Single set_page_config)
st.set_page_config(page_title="Recommendations", page_icon="🎯", layout="wide")
apply_custom_theme()

# Custom Glassmorphic Styling Overrides for Recommendations Page
st.markdown("""
<style>
/* STYLISH GLOWING BUTTON */
div.stButton > button {
    background: linear-gradient(135deg, #6366f1 0%, #a855f7 50%, #ec4899 100%) !important;
    color: white !important;
    font-size: 1.1rem !important;
    font-weight: 800 !important;
    border-radius: 12px !important;
    padding: 12px 28px !important;
    border: none !important;
    width: 100% !important;
    box-shadow: 0 4px 20px rgba(168, 85, 247, 0.4) !important;
    transition: all 0.3s ease-in-out !important;
    letter-spacing: 0.5px;
}
div.stButton > button:hover {
    transform: translateY(-3px) scale(1.01) !important;
    box-shadow: 0 8px 30px rgba(236, 72, 153, 0.6) !important;
    cursor: pointer;
}

/* CARD CONTAINER */
.card-wrapper {
    margin-bottom: 25px;
    perspective: 1000px;
}

/* MOVIE TITLE TEXT STYLING BELOW CARD */
.movie-title-text {
    color: #f8fafc;
    font-weight: 700;
    text-align: center;
    font-size: 0.95rem;
    margin-top: 10px;
    height: 42px;
    overflow: hidden;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
}

/* METADATA BADGES BELOW TITLE */
.meta-container {
    display: flex;
    justify-content: center;
    gap: 6px;
    margin-top: 6px;
}
.rating-badge {
    background: rgba(245, 158, 11, 0.15);
    color: #f59e0b;
    border: 1px solid rgba(245, 158, 11, 0.4);
    font-size: 0.75rem;
    font-weight: 800;
    padding: 3px 10px;
    border-radius: 12px;
    backdrop-filter: blur(6px);
}
.genre-badge {
    background: rgba(99, 102, 241, 0.15);
    color: #a5b4fc;
    border: 1px solid rgba(99, 102, 241, 0.4);
    font-size: 0.75rem;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 12px;
    backdrop-filter: blur(6px);
}

/* ANIMATED GLASS CARD BASE */
.card-base {
    border-radius: 18px;
    height: 310px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 16px;
    position: relative;
    overflow: hidden;
    -webkit-backdrop-filter: blur(16px);
    backdrop-filter: blur(16px);
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.4);
    transition: all 0.4s ease-in-out;
}
.card-base:hover {
    transform: translateY(-10px) rotateX(4deg);
    box-shadow: 0 15px 35px rgba(129, 140, 248, 0.3);
}

/* GLASS THEME GRADIENTS */
.theme-0 { background: linear-gradient(135deg, rgba(15, 23, 42, 0.7) 0%, rgba(49, 46, 129, 0.7) 100%); border: 1px solid rgba(99, 102, 241, 0.5); }
.theme-0 .anim-icon { animation: anim-float 3s ease-in-out infinite; }

.theme-1 { background: linear-gradient(135deg, rgba(24, 24, 27, 0.7) 0%, rgba(112, 26, 117, 0.7) 100%); border: 1px solid rgba(244, 63, 94, 0.5); }
.theme-1 .anim-icon { animation: anim-pulse 2s infinite; }

.theme-2 { background: linear-gradient(135deg, rgba(2, 44, 34, 0.7) 0%, rgba(6, 95, 70, 0.7) 100%); border: 1px solid rgba(16, 185, 129, 0.5); }
.theme-2 .anim-icon { animation: anim-rotate 4s linear infinite; }

.theme-3 { background: linear-gradient(135deg, rgba(12, 74, 110, 0.7) 0%, rgba(3, 105, 161, 0.7) 100%); border: 1px solid rgba(56, 189, 248, 0.5); }
.theme-3 .anim-icon { animation: anim-sway 2.5s ease-in-out infinite; }

.theme-4 { background: linear-gradient(135deg, rgba(69, 26, 3, 0.7) 0%, rgba(154, 52, 18, 0.7) 100%); border: 1px solid rgba(249, 115, 22, 0.5); }
.theme-4 .anim-icon { animation: anim-bounce 2s infinite; }

.card-badge {
    background: rgba(255, 255, 255, 0.18);
    color: #ffffff;
    font-size: 0.7rem;
    font-weight: 800;
    padding: 4px 10px;
    border-radius: 20px;
    align-self: center;
    backdrop-filter: blur(6px);
}
.anim-icon {
    font-size: 3.5rem;
    text-align: center;
    margin: auto 0;
}

/* KEYFRAME ANIMATIONS */
@keyframes anim-float { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-12px); } }
@keyframes anim-pulse { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.18); } }
@keyframes anim-rotate { 0% { transform: rotate(0deg); } 50% { transform: rotate(15deg); } 100% { transform: rotate(0deg); } }
@keyframes anim-sway { 0%, 100% { transform: translateX(0px); } 50% { transform: translateX(10px) rotate(5deg); } }
@keyframes anim-bounce { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-10px); } }
</style>
""", unsafe_allow_html=True)

# 2. Helper Functions
def get_smart_icon(title, genre=""):
    text = (str(title) + " " + str(genre)).lower()
    
    if any(w in text for w in ["dark", "phantom", "shadow", "night", "ghost", "crimson"]):
        return "👻"
    elif any(w in text for w in ["cosmic", "space", "star", "realm", "galaxy", "alien", "frontier"]):
        return "🪐"
    elif any(w in text for w in ["rise", "king", "empire", "throne", "crown", "legacy"]):
        return "👑"
    elif any(w in text for w in ["war", "silent", "action", "agent", "fight", "bullet"]):
        return "⚡"
    elif any(w in text for w in ["love", "heart", "romance", "whisper"]):
        return "💖"
    elif any(w in text for w in ["dragon", "magic", "wonder", "monster"]):
        return "🐉"
    elif any(w in text for w in ["comedy", "funny", "laugh"]):
        return "🎭"
    else:
        return "🍿"

def fetch_poster_by_title(movie_title):
    try:
        api_key = "c7ec19ffd3279641fb606d19ceb9bb1"
        clean_title = movie_title.split('(')[0].strip()
        
        url = f"https://api.themoviedb.org/3/search/movie?api_key={api_key}&query={requests.utils.quote(clean_title)}"
        response = requests.get(url, timeout=3).json()
        results = response.get('results', [])
        
        if results and results[0].get('poster_path'):
            return {"type": "real", "url": "https://image.tmdb.org/t/p/w500" + results[0]['poster_path']}
    except Exception:
        pass
    
    return {"type": "animated", "title": movie_title}

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    
    recommended_details = []
    
    for i in distances[1:6]:
        row = movies.iloc[i[0]]
        rec_title = row.title
        
        rec_genre = row['genre'] if 'genre' in movies.columns else "Sci-Fi"
        rec_rating = f"{row['critic_score']:.1f}" if 'critic_score' in movies.columns else "8.2"
        
        poster_info = fetch_poster_by_title(rec_title)
        smart_icon = get_smart_icon(rec_title, str(rec_genre))
        
        recommended_details.append({
            "title": rec_title,
            "poster": poster_info,
            "genre": rec_genre,
            "rating": rec_rating,
            "icon": smart_icon
        })
        
    return recommended_details

# 3. Load Pickle Files
try:
    movies = pickle.load(open("movies_list.pkl", "rb"))
    similarity = pickle.load(open("similarity.pkl", "rb"))
    movies_list = movies['title'].values
except Exception:
    st.error("⚠️ Could not load pickle files. Please run `python create_pickle.py` first.")
    st.stop()

# 4. User Interface Header Hero Card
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
            🎬 Smart Movie Recommender Engine
        </h1>
        <p style="
            color: #c7d2fe;
            font-size: 0.98rem;
            margin: 0;
            font-weight: 400;
        ">
            Select any movie from the dropdown to automatically generate intelligent movie recommendations.
        </p>
    </div>
""", unsafe_allow_html=True)

selected_movie = st.selectbox(
    "Select or search for a movie from the list:",
    movies_list
)

if st.button("🚀 Show Recommendations"):
    with st.spinner("Fetching smart recommendations..."):
        recommendations = recommend(selected_movie)
        
        cols = st.columns(5)
        for i in range(5):
            rec = recommendations[i]
            with cols[i]:
                st.markdown('<div class="card-wrapper">', unsafe_allow_html=True)
                
                if rec["poster"]["type"] == "real":
                    st.image(rec["poster"]["url"], use_container_width=True)
                else:
                    theme_class = f"theme-{i}"
                    st.markdown(f"""
                        <div class="card-base {theme_class}">
                            <div class="card-badge">MATCH {i+1}</div>
                            <div class="anim-icon">{rec['icon']}</div>
                            <div style="font-weight: bold; color: white; font-size: 0.88rem; text-align: center;">{rec['title']}</div>
                        </div>
                    """, unsafe_allow_html=True)
                
                st.markdown(f'<div class="movie-title-text">{rec["title"]}</div>', unsafe_allow_html=True)
                
                st.markdown(f"""
                    <div class="meta-container">
                        <span class="rating-badge">⭐ {rec['rating']}</span>
                        <span class="genre-badge">{rec['genre']}</span>
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown('</div>', unsafe_allow_html=True)