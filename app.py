import streamlit as st
import pickle   
import pandas as pd
import requests

with open('movies_list.pkl','rb') as f:
    movies,cosine_sim=pickle.load(f)

    def get_recommendations(title):
        index = movies[movies['title'] == title].index[0]
        sim_scores = list(enumerate(cosine_sim[index]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores=sim_scores[1:11]
        movie_indices = [i[0] for i in sim_scores]
        return movies['title'].iloc[movie_indices]
    


import requests

def fetch_poster(movie_id):
    api_key = "5951f278e1e68346310574067113e16f"  # put your TMDb key here
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"
    
    try:
        data = requests.get(url).json()
        poster_path = data.get('poster_path')
        
        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"
        else:
            return None
    except:
        return None

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = cosine_sim[movie_index]
    
    movies_list = sorted(list(enumerate(distances)),
                         reverse=True,
                         key=lambda x: x[1])[1:11]
    
    recommended_movies = []
    recommended_posters = []
    
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))
    
    return recommended_movies, recommended_posters

# -----------------------------
# STREAMLIT UI
# -----------------------------
st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a movie:",
    movies['title'].values
)

# -----------------------------
# BUTTON ACTION
# -----------------------------
if st.button("Show Recommendations"):
    
    names, posters = recommend(selected_movie_name)
    
    st.subheader("Top Recommendations:")
    
    # Display in 2 rows (5 each)
    for i in range(0, 10, 5):
        cols = st.columns(5)
        
        for col, j in zip(cols, range(i, i+5)):
            with col:
                if posters[j]:
                    st.image(posters[j])
                st.write(names[j])