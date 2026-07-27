import os
import pickle
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def main():
    print("⏳ Processing dataset and generating pkl files...")

    # Data file check
    data_path = "data/movies.csv"
    if not os.path.exists(data_path):
        # Fallback if csv is in main directory
        if os.path.exists("movies.csv"):
            data_path = "movies.csv"
        else:
            print("❌ Error: movies.csv not found!")
            return

    df = pd.read_csv(data_path)

    # Required column name mappings
    if 'genres' in df.columns and 'genre' not in df.columns:
        df['genre'] = df['genres']
    if 'imdb_score' in df.columns and 'critic_score' not in df.columns:
        df['critic_score'] = df['imdb_score']

    # Missing value handling
    df['title'] = df['title'].fillna("Unknown")
    df['genre'] = df['genre'].fillna("Drama")
    if 'critic_score' in df.columns:
        df['critic_score'] = df['critic_score'].fillna(7.0)

    # Compute Similarity
    feature_text = df['title'].astype(str) + " " + df['genre'].astype(str)
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(feature_text)
    similarity = cosine_similarity(tfidf_matrix, tfidf_matrix)

    # Save exact pickle names required by app
    pickle.dump(df, open("movies_list.pkl", "wb"))
    pickle.dump(similarity, open("similarity.pkl", "wb"))

    print("✅ Created movies_list.pkl")
    print("✅ Created similarity.pkl")
    print("🎉 Done! Refresh Streamlit now.")

if __name__ == "__main__":
    main()