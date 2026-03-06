# accounts/recommendation.py
import pandas as pd
import numpy as np
import os
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer
from .tmdb_helper import get_tmdb_poster

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def safe_read_csv(filename):
    """Safely read CSV with fallback handling."""
    filepath = os.path.join(BASE_DIR, filename)
    try:
        df = pd.read_csv(filepath, on_bad_lines='skip', encoding='utf-8')
        print(f"[OK] Loaded {filename} successfully with {len(df)} records.")
        return df
    except Exception as e:
        print(f"[ERROR] Error loading {filename}: {e}")
        return pd.DataFrame()

# Load datasets
movies = safe_read_csv("movies.csv")
ratings = safe_read_csv("ratings.csv")

# === HYBRID RECOMMENDER (basic version for account use) ===
def hybrid_recommend(user_id, top_n=40):
    """Return top-N recommended movies using hybrid (content + collaborative) filtering."""
    if movies.empty or ratings.empty:
        print("[ERROR] CSV files not loaded properly.")
        return []

    # --- Content-based ---
    if 'genres' in movies.columns:
        movies['genres'] = movies['genres'].fillna('')
        cv = CountVectorizer(tokenizer=lambda x: x.split('|'))
        genre_matrix = cv.fit_transform(movies['genres'])
        content_sim = cosine_similarity(genre_matrix)
    else:
        print("[ERROR] 'genres' column not found in movies.csv")
        return []

    # --- Collaborative filtering ---
    user_movie_matrix = ratings.pivot_table(index='userId', columns='movieId', values='rating').fillna(0)
    collab_sim = cosine_similarity(user_movie_matrix)
    collab_sim_df = pd.DataFrame(collab_sim, index=user_movie_matrix.index, columns=user_movie_matrix.index)

    if user_id not in collab_sim_df.index:
        print(f"[ERROR] User {user_id} not found in ratings.")
        return []

    # Get similar users with their similarity scores
    similar_users = collab_sim_df[user_id].sort_values(ascending=False)[1:51]
    similar_user_ids = similar_users.index.tolist()

    # Get ratings from similar users
    user_ratings = ratings[ratings['userId'].isin(similar_user_ids)]
    mean_ratings = user_ratings.groupby('movieId')['rating'].mean().sort_values(ascending=False)
    top_movie_ids = mean_ratings.head(top_n * 2).index  # Get 2x to ensure enough matches
    
    print(f"[DEBUG] Requesting {top_n} movies, found {len(top_movie_ids)} movie IDs")

    recommendations = movies[movies['movieId'].isin(top_movie_ids)]
    print(f"[DEBUG] Matched {len(recommendations)} movies in dataset")
    
    # Sort by mean rating to get top movies
    recommendations = recommendations.copy()
    recommendations['mean_rating'] = recommendations['movieId'].map(mean_ratings)
    recommendations = recommendations.sort_values('mean_rating', ascending=False).head(top_n)
    
    # Add poster URLs and calculate proper scores
    result = []
    for _, movie in recommendations.iterrows():
        movie_id = movie['movieId']
        
        # Calculate similarity score (0-100)
        movie_idx = movies[movies['movieId'] == movie_id].index[0]
        avg_content_sim = content_sim[movie_idx].mean() * 100
        
        # Get average rating from similar users
        avg_rating = mean_ratings.get(movie_id, 3.5)
        
        # Get TMDB data
        from .tmdb_helper import get_tmdb_data
        tmdb_data = get_tmdb_data(movie['title'])
        if tmdb_data and tmdb_data.get('vote_average', 0) > 0:
            tmdb_rating = tmdb_data['vote_average']
            vote_count = tmdb_data.get('vote_count', 0)
        else:
            tmdb_rating = avg_rating * 2  # Convert 5-scale to 10-scale if no TMDB data
            vote_count = 0
        
        poster_url = get_tmdb_poster(movie['title'])
        movie_dict = {
            'movieId': movie_id,
            'title': movie['title'],
            'genre': movie['genres'],
            'description': f"Genres: {movie['genres']}",
            'poster_url': poster_url,
            'similarity': round(avg_content_sim, 1),
            'score': round(tmdb_rating, 1),
            'votes': vote_count
        }
        result.append(movie_dict)
    
    print(f"[DEBUG] Returning {len(result)} recommendations")
    return result


# === EMOTION RECOMMENDER ===
def get_emotion_based_movies(emotion):
    """Return emotion-specific movie suggestions."""
    emotion_to_genres = {
        'happy': ['Comedy', 'Family', 'Animation'],
        'sad': ['Drama', 'Romance'],
        'angry': ['Action', 'Thriller'],
        'fear': ['Horror', 'Mystery'],
        'surprise': ['Adventure', 'Fantasy'],
        'disgust': ['Crime', 'Drama'],
        'neutral': ['Drama', 'Family']
    }

    genres = emotion_to_genres.get(emotion.lower(), ['Drama'])
    if movies.empty:
        print("[ERROR] Movies CSV not loaded.")
        return []

    mask = movies['genres'].apply(lambda g: any(genre in g for genre in genres))
    recommended = movies[mask]
    if recommended.empty:
        recommended = movies.sample(10)

    recommended = recommended.copy()
    recommended['score'] = np.random.uniform(3.0, 5.0, len(recommended))
    
    # Add poster URLs
    result = []
    for _, movie in recommended.head(10).iterrows():
        poster_url = get_tmdb_poster(movie['title'])
        movie_dict = {
            'movieId': movie['movieId'],
            'title': movie['title'],
            'genres': movie['genres'],
            'score': movie['score'],
            'poster_url': poster_url
        }
        result.append(movie_dict)
    
    return result
