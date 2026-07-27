"""
Recommendation Engine
"""
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommender:
    def __init__(self, model, preprocessor, df):
        self.model = model
        self.preprocessor = preprocessor
        self.df = df.copy()
        self.similarity_matrix = None

    def compute_content_similarity(self):
        genre_cols = [c for c in self.df.columns if c.startswith("genre_")]
        feature_cols = ["duration_minutes", "release_year", "popularity", "vote_count"] + genre_cols
        features = self.df[feature_cols].fillna(0)
        features_norm = (features - features.mean()) / (features.std() + 1e-8)
        self.similarity_matrix = cosine_similarity(features_norm)
        return self.similarity_matrix

    def recommend(self, genre=None, country=None, min_rating=0.0, 
                  year_range=None, max_duration=None, top_n=10):
        filtered = self.df.copy()
        if genre and genre != "All":
            filtered = filtered[filtered["genres"].str.contains(genre, case=False, na=False)]
        if country and country != "All":
            filtered = filtered[filtered["country"] == country]
        if min_rating > 0:
            filtered = filtered[filtered["imdb_score"] >= min_rating]
        if year_range:
            filtered = filtered[
                (filtered["release_year"] >= year_range[0]) & 
                (filtered["release_year"] <= year_range[1])
            ]
        if max_duration:
            filtered = filtered[filtered["duration_minutes"] <= max_duration]

        if len(filtered) == 0:
            return pd.DataFrame()

        filtered["recommend_score"] = (
            filtered["imdb_score"] * 0.7 + 
            (filtered["popularity"] / filtered["popularity"].max()) * 3 * 0.3
        )
        recommendations = filtered.nlargest(top_n, "recommend_score")
        return recommendations[["title", "genres", "release_year", "duration_minutes",
                               "country", "director", "imdb_score", "popularity", 
                               "description", "recommend_score"]].reset_index(drop=True)

    def get_similar_movies(self, movie_title, top_n=10):
        if self.similarity_matrix is None:
            self.compute_content_similarity()
        idx = self.df[self.df["title"].str.lower() == movie_title.lower()].index
        if len(idx) == 0:
            idx = self.df[self.df["title"].str.lower().str.contains(movie_title.lower())].index
        if len(idx) == 0:
            return pd.DataFrame()
        movie_idx = idx[0]
        sim_scores = list(enumerate(self.similarity_matrix[movie_idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:top_n+1]
        movie_indices = [i[0] for i in sim_scores]
        return self.df.iloc[movie_indices][["title", "genres", "release_year", 
                                           "imdb_score", "popularity", "description"]]

    def get_trending(self, n=10):
        recent = self.df[self.df["release_year"] >= 2015]
        if len(recent) < n:
            recent = self.df
        recent["trend_score"] = (
            recent["popularity"] * 0.5 + 
            recent["imdb_score"] * 10 + 
            recent["vote_count"] / 1000
        )
        return recent.nlargest(n, "trend_score")[["title", "genres", "release_year",
                                                   "imdb_score", "popularity", "description"]]

    def get_genre_insights(self):
        genre_stats = []
        for genre in self.preprocessor.genre_cols:
            mask = self.df[f"genre_{genre}"] == 1
            if mask.sum() > 0:
                genre_stats.append({
                    "genre": genre,
                    "count": mask.sum(),
                    "avg_rating": self.df[mask]["imdb_score"].mean(),
                    "avg_popularity": self.df[mask]["popularity"].mean(),
                    "avg_duration": self.df[mask]["duration_minutes"].mean()
                })
        return pd.DataFrame(genre_stats).sort_values("avg_rating", ascending=False)
