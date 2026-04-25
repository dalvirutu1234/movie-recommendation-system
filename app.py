import streamlit as st

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# --- Custom CSS ---
st.markdown("""
<style>
/* Full page background */
.stApp {
    background-image: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSZCUawa-HlL9PPIT0n3waOdiyanYWtw1WcUA&s");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* Dark overlay */
.main::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0,0,0,0.7);
    z-index: -1;
}

/* Center content */
.center-box {
    text-align: center;
    margin-top: 20vh;
    color: white;
}

/* Big title */
.title {
    font-size: 60px;
    font-weight: bold;
}

/* Subtitle */
.subtitle {
    font-size: 22px;
    margin-top: 10px;
    color: #ccc;
}

/* Button style */
.stButton>button {
    background-color: red;
    color: white;
    font-size: 18px;
    padding: 12px 30px;
    border-radius: 5px;
    border: none;
}

.stButton>button:hover {
    background-color: darkred;
}
</style>
""", unsafe_allow_html=True)

# --- UI Layout ---
st.markdown('<div class="center-box">', unsafe_allow_html=True)

st.markdown('<div class="title">🎬 Unlimited Movies, Shows, and More</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Discover your next favorite movie instantly</div>', unsafe_allow_html=True)

st.write("")

if st.button("Get Started"):
    st.switch_page("pages/Movie_App.py")

st.markdown('</div>', unsafe_allow_html=True)