import streamlit as st
import pickle
import joblib
import nltk
import sklearn
import pandas

st.title("Movie recommendation System")

with open("movies.pickle",'rb') as m:
    movies=pickle.load(m)

with open("similarity.joblib",'rb') as s:
    similarity=joblib.load(s)

def recommend(movie):
    movie=movie.lower().strip()
    if movie not in movies['title'].values:
        return "Movie not found!"

    movie_index=movies[movies['title']==movie].index[0]


    recommendations=similarity[movie_index]

    movie_list=sorted(enumerate(recommendations),reverse=True, key=lambda x:x[1])[1:6]

    recommended_movies=[]

    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies



movies_names=movies['title'].values


movie=st.selectbox("Enter Movie Name",movies_names)

if st.button("Recommend"):
    l=recommend(movie)
    st.write("The Recommended movies are:")
    for i in l:
        st.write(i)