import pandas as pd
import ast
import os
import requests
from dotenv import load_dotenv
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load environment variables
load_dotenv()
API_TOKEN = os.getenv("TMDB_API_TOKEN")
#loading data
movies = pd.read_csv('tmdb_5000_movies.csv')
credits = pd.read_csv('tmdb_5000_credits.csv')
movies = movies.merge(credits, on='title')

##print(movies.shape)

#inspecting the data 
movies = movies[
    ["id", "title", "overview", "genres",
     "keywords", "cast", "crew", "release_date"]
]
##print(movies.head(5))

#cleaning data
movies = movies.dropna()
movies = movies.drop_duplicates()
movies = movies.reset_index(drop=True)
##print(len(movies))

#keeping only key details
def names(text):
    return[d["name"] for d in ast.literal_eval(text)]
def director(text):
    return[d["name"] for d in ast.literal_eval(text)
        if d["job"] == "Director"]
movies["genres"] = movies["genres"].apply(names)
movies["keywords"] = movies["keywords"].apply(names)
movies["cast"] = movies["cast"].apply(
    lambda x: names(x)[:3])
movies["crew"] = movies["crew"].apply(director)

#joining data, removing spaces
movies["overview"] = movies["overview"].apply(
    lambda x: x.split())
for col in ["genres", "keywords", "cast", "crew"]:
    movies[col] = movies[col].apply(
        lambda x: [i.replace(" ", "") for i in x]
    )

#comvbining features
movies["tags"] = (
    movies["overview"] +
    movies["genres"] +
    movies["keywords"] +
    movies["cast"] +
    movies["crew"]
)

#text preprocessing
ps = PorterStemmer()
movies["tags"] = movies["tags"].apply(
    lambda x: " ".join(x).lower())
movies["tags"] = movies["tags"].apply(
    lambda x: " ".join(ps.stem(w) for w in x.split()))

#vectorization
tfidf = TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)

tfidf_vectors = tfidf.fit_transform(movies["tags"])

# calculating similarity
tfidf_similarity = cosine_similarity(tfidf_vectors)


def recommend(movie):
    match = movies[movies["title"].str.lower() == movie.lower()]

    if match.empty:
        print(f"Movie '{movie}' not found.")
        return []
    index = match.index[0]
    scores = list(enumerate(tfidf_similarity[index]))
    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )
    recommendations = []
    for i, score in scores[1:6]:
        recommendations.append({
            "title": movies.iloc[i].title,
            "similarity": round(float(score), 3),
            "movie_id": movies.iloc[i].id
        })
    return recommendations

def get_movie_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "accept": "application/json"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        poster_path = data["poster_path"]

        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"

    return None