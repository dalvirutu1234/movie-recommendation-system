import streamlit as st
import pickle
import pandas as pd
import requests


st.set_page_config(
    page_title="Movie Recommender 🎬",
    page_icon="🎥",
    layout="wide"
)



# Hide sidebar here
st.markdown("""
<style>
[data-testid="stSidebar"] {
    display: none;
}
header {visibility: hidden;}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)



import os

def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "..", "style.css")
    
    with open(css_path, "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()



def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=6803007485220ef47131e8d49599e32c&language=en-US"
    data = requests.get(url).json()
    
    poster_path = data.get('poster_path')
    
    if poster_path:
        return "https://image.tmdb.org/t/p/w500/" + poster_path
    else:
        return None

    

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id   # ⚠️ IMPORTANT
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters


movies_dict = pickle.load(open('movie_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)

similarity =  pickle.load(open('similarity.pkl','rb'))

if st.button("⬅ Back to Home"):
    st.switch_page("app.py")


st.title("Movie Recommendation System")


st.markdown("### 🎯 Select your favorite movie")
selected_movie_name = st.selectbox(
    "",
    movies['title'].values
)



if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(names[0])
        st.image(posters[0])

    with col2:
        st.text(names[1])
        st.image(posters[1])

    with col3:
        st.text(names[2])
        st.image(posters[2])

    with col4:
        st.text(names[3])
        st.image(posters[3])

    with col5:
        st.text(names[4])
        st.image(posters[4])