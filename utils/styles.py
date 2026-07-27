import streamlit as st

def apply_custom_theme():
    """
    Applies modern dark cinematic background with true Glassmorphism effect across Streamlit components.
    """
    st.markdown("""
        <style>
        /* 1. GLOBAL BACKGROUND WITH GRADIENT */
        .stApp {
            background: radial-gradient(circle at 50% -20%, #1e1b4b 0%, #0f172a 60%, #020617 100%) !important;
            color: #f8fafc !important;
        }

        /* 2. FORCE TRANSPARENCY ON STREAMLIT CONTAINERS FOR GLASS EFFECT */
        [data-testid="stHeader"], 
        [data-testid="stToolbar"],
        .main .block-container {
            background: transparent !important;
        }

        /* 3. PURE GLASSMORPHISM SIDEBAR */
        [data-testid="stSidebar"] {
            background: rgba(15, 23, 42, 0.45) !important;
            -webkit-backdrop-filter: blur(20px) saturate(180%) !important;
            backdrop-filter: blur(20px) saturate(180%) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.15) !important;
            box-shadow: 4px 0 30px rgba(0, 0, 0, 0.5) !important;
        }

        /* Sidebar Header and Nav Transparency */
        [data-testid="stSidebarHeader"], 
        [data-testid="stSidebarUserContent"],
        [data-testid="stSidebarNav"] {
            background: transparent !important;
        }

        /* Glass Sidebar Links */
        [data-testid="stSidebarNav"] ul li div a {
            background: rgba(255, 255, 255, 0.05) !important;
            -webkit-backdrop-filter: blur(10px) !important;
            backdrop-filter: blur(10px) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 12px !important;
            margin: 4px 10px !important;
            padding: 10px 14px !important;
            color: #cbd5e1 !important;
            transition: all 0.3s ease !important;
        }

        [data-testid="stSidebarNav"] ul li div a:hover {
            background: rgba(99, 102, 241, 0.3) !important;
            border-color: rgba(129, 140, 248, 0.5) !important;
            color: #ffffff !important;
            box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3) !important;
        }

        /* Active Selected Page Link */
        [data-testid="stSidebarNav"] ul li div a[aria-current="page"] {
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.6) 0%, rgba(168, 85, 247, 0.6) 100%) !important;
            border: 1px solid rgba(255, 255, 255, 0.3) !important;
            color: #ffffff !important;
            font-weight: 700 !important;
            box-shadow: 0 6px 20px rgba(168, 85, 247, 0.4) !important;
        }

        /* 4. GLASS CARDS & EXPANDERS */
        .stExpander, 
        div[data-testid="stForm"],
        div[data-baseweb="card"] {
            background: rgba(30, 41, 59, 0.4) !important;
            -webkit-backdrop-filter: blur(16px) saturate(180%) !important;
            backdrop-filter: blur(16px) saturate(180%) !important;
            border: 1px solid rgba(255, 255, 255, 0.12) !important;
            border-radius: 16px !important;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37) !important;
        }

        /* 5. GLASS INPUT FIELDS & DROPDOWNS */
        div[data-baseweb="select"] > div, 
        .stTextInput input, 
        .stNumberInput input {
            background: rgba(15, 23, 42, 0.5) !important;
            -webkit-backdrop-filter: blur(10px) !important;
            backdrop-filter: blur(10px) !important;
            border: 1px solid rgba(255, 255, 255, 0.15) !important;
            border-radius: 10px !important;
            color: #ffffff !important;
        }

        /* Dropdown Menu Glass Popover */
        div[data-baseweb="popover"] > div {
            background: rgba(15, 23, 42, 0.85) !important;
            -webkit-backdrop-filter: blur(20px) !important;
            backdrop-filter: blur(20px) !important;
            border: 1px solid rgba(255, 255, 255, 0.15) !important;
        }

        /* Typography */
        h1, h2, h3, h4 { color: #f8fafc !important; }
        p, label, span { color: #cbd5e1 !important; }
        </style>
    """, unsafe_allow_html=True)