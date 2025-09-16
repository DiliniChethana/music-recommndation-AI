import streamlit as st
from recommend import df, recommend_songs

# ------------------------------
# Page Config
# ------------------------------
st.set_page_config(
    page_title="Music Recommender 🎵",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------
# Custom CSS: Black sidebar selectbox + compact black button
# ------------------------------
st.markdown(
    """
    <style>
    header, footer, #MainMenu { visibility: hidden; }

    /* Main background with gradient */
    .stApp {
        background: linear-gradient(135deg, #FF8C00, #FF4500, #FFA500);
        color: #1b1b2f;
        font-family: 'Consolas', monospace;
    }

    /* Sidebar styling */
    .stSidebar {
        background: linear-gradient(180deg, #FFA500, #FF8C00, #FFB84D);
        color: #1b1b2f;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 0 25px rgba(255, 140, 0, 0.6);
    }
    .stSidebar h2, .stSidebar p, .stSidebar label {
        color: #1b1b2f !important;
        font-weight: bold;
        text-shadow: 1px 1px 2px #ffffff50;
    }

    /* Black selectbox with orange text */
    div.stSelectbox > div[role="combobox"] > div {
        background-color: #1b1b1b !important;
        color: #FFA500 !important;
        font-weight: bold;
        border-radius: 8px;
        padding: 0.3em 0.5em;
    }
    div.stSelectbox > div[role="combobox"] > div:hover {
        background-color: #333333 !important;
        color: #FFA500 !important;
    }

    .card {
        background: linear-gradient(135deg, #FFD580, #FFB84D);
        padding: 20px;
        margin: 15px 5px;
        border-radius: 15px;
        box-shadow: 0 0 20px rgba(255, 165, 0, 0.7);
        transition: transform 0.3s, box-shadow 0.3s;
    }
    .card:hover {
        transform: scale(1.07);
        box-shadow: 0 0 40px rgba(255, 69, 0, 0.9);
    }

    .song-title { font-weight: bold; font-size: 20px; color: #1b1b2f; }
    .song-details { color: #4d1f00; font-size: 14px; }

    /* Smaller black button */
    .stButton>button {
        background-color: #1b1b1b;
        color: #FFA500;
        font-weight: bold;
        font-size: 16px;
        border-radius: 10px;
        padding: 0.4em 0.8em;
        width: auto;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #333333;
        color: #ffffff;
        transform: scale(1.05);
        box-shadow: 0 0 15px #FFA500;
    }

    @media (max-width: 1200px) { .stColumns > div { flex: 1 1 45% !important; } }
    @media (max-width: 768px) { .stColumns > div { flex: 1 1 100% !important; } }

    .stMarkdown h1 { color: #1b1b2f; font-size: 36px; font-weight: bold; text-shadow: 1px 1px 3px #ffffff50; }
    .stMarkdown p { color: #1b1b2f; font-size: 18px; text-shadow: 1px 1px 2px #ffffff50; }
    </style>
    """,
    unsafe_allow_html=True
)

# ------------------------------
# Page Title
# ------------------------------
st.markdown("<h1>🎶 Instant Music Recommender</h1>", unsafe_allow_html=True)
st.markdown("<p>Find your favorite tracks and explore similar songs instantly!</p>", unsafe_allow_html=True)

# ------------------------------
# Sidebar
# ------------------------------
with st.sidebar:
    st.markdown("<h2>🎵 Select a Song</h2>", unsafe_allow_html=True)
    song_list = sorted(df['song'].dropna().unique())
    selected_song = st.selectbox("", song_list)

# ------------------------------
# Recommend Button
# ------------------------------
if st.button("🚀 Recommend Similar Songs"):
    with st.spinner("Finding similar songs..."):
        recommendations = recommend_songs(selected_song)
        if recommendations is None or recommendations.empty:
            st.warning("⚠️ Sorry, song not found or no recommendations available.")
        else:
            st.success(f"Top {len(recommendations)} similar songs for '{selected_song}':")
            num_cols = 3
            cols = st.columns(num_cols)
            for idx, row in recommendations.iterrows():
                col = cols[idx % num_cols]
                col.markdown(
                    f"""
                    <div class="card">
                        <div class="song-title">{row['song']}</div>
                        <div class="song-details">{row.get('artist', 'Unknown Artist')} | {row.get('genre', 'Unknown Genre')}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
