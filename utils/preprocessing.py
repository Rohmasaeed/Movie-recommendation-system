"""
Data Preprocessing & Feature Engineering Pipeline
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
import joblib

class MovieDataPreprocessor:
    def __init__(self):
        self.numeric_features = ["release_year", "duration_minutes", "budget", 
                                "revenue", "popularity", "vote_count"]
        self.categorical_features = ["country", "language", "movie_type"]
        self.target = "imdb_score"
        self.preprocessor = None
        self.top_directors = None
        self.genre_cols = None

    def clean_data(self, df):
        df = df.copy()
        df = df.drop_duplicates(subset=["title", "release_year"])
        df["budget"] = df["budget"].fillna(df["budget"].median())
        df["revenue"] = df["revenue"].fillna(0)
        df["duration_minutes"] = df["duration_minutes"].fillna(df["duration_minutes"].median())
        df["popularity"] = df["popularity"].fillna(df["popularity"].median())
        df["vote_count"] = df["vote_count"].fillna(0)
        df = df[df["duration_minutes"] <= 300]
        df = df[df["imdb_score"] > 0]
        df = df[df["imdb_score"] <= 10]

        df["profit"] = df["revenue"] - df["budget"]
        df["roi"] = df["profit"] / (df["budget"] + 1)
        df["log_budget"] = np.log1p(df["budget"])
        df["log_revenue"] = np.log1p(df["revenue"])
        df["log_vote_count"] = np.log1p(df["vote_count"])
        df["movie_age"] = 2024 - df["release_year"]
        df["is_recent"] = (df["release_year"] >= 2010).astype(int)
        df["is_high_budget"] = (df["budget"] > df["budget"].quantile(0.75)).astype(int)

        director_ratings = df.groupby("director")["imdb_score"].mean()
        self.top_directors = set(director_ratings[director_ratings >= director_ratings.quantile(0.8)].index)
        df["is_top_director"] = df["director"].isin(self.top_directors).astype(int)

        all_genres = set()
        for genres in df["genres"].dropna():
            all_genres.update(genres.split("|"))
        self.genre_cols = sorted(all_genres)

        for genre in self.genre_cols:
            df[f"genre_{genre}"] = df["genres"].str.contains(genre, regex=False).fillna(0).astype(int)

        return df

    def build_preprocessor(self, df):
        numeric_transformer = StandardScaler()
        categorical_transformer = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
        self.preprocessor = ColumnTransformer(
            transformers=[
                ("num", numeric_transformer, self.numeric_features),
                ("cat", categorical_transformer, self.categorical_features)
            ], remainder="drop"
        )
        return self.preprocessor

    def prepare_features(self, df, fit=True):
        df = self.clean_data(df)
        base_features = self.numeric_features + self.categorical_features
        feature_cols = base_features + ["profit", "roi", "log_budget", "log_revenue", 
                                       "log_vote_count", "movie_age", "is_recent", 
                                       "is_high_budget", "is_top_director"] +                       [f"genre_{g}" for g in self.genre_cols]
        X = df[feature_cols].copy()
        y = df[self.target].copy() if self.target in df.columns else None
        X = X.fillna(0)

        if fit:
            self.build_preprocessor(df)
            X_processed = self.preprocessor.fit_transform(X)
        else:
            X_processed = self.preprocessor.transform(X)

        return X_processed, y, df

    def save(self, path="models/preprocessor.pkl"):
        joblib.dump({
            "preprocessor": self.preprocessor,
            "top_directors": self.top_directors,
            "genre_cols": self.genre_cols,
            "numeric_features": self.numeric_features,
            "categorical_features": self.categorical_features
        }, path)

    def load(self, path="models/preprocessor.pkl"):
        state = joblib.load(path)
        self.preprocessor = state["preprocessor"]
        self.top_directors = state["top_directors"]
        self.genre_cols = state["genre_cols"]
        self.numeric_features = state["numeric_features"]
        self.categorical_features = state["categorical_features"]
        return self
# In utils/preprocessing.py

def clean_data(self, df):
    df = df.copy()
    
    # Safe check: Only filter imdb_score if it exists (e.g., during training/dataset cleaning)
    if "imdb_score" in df.columns:
        df = df[df["imdb_score"] > 0]
        
    
    return df