"""
Exploratory Data Analysis (EDA)
Comprehensive analysis of the movie dataset.
"""
import sys
sys.path.append("..")

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from utils.visualizations import *
import plotly.io as pio

# Set style
plt.style.use("dark_background")
sns.set_palette("husl")

# 1. Load Data
print("Loading data...")
df = pd.read_csv("../data/movies.csv")
print(f"Dataset shape: {df.shape}")
print(f"\nColumns: {df.columns.tolist()}")

# 2. Basic Statistics
print("\n" + "="*60)
print("BASIC STATISTICS")
print("="*60)
print(df.describe())

# 3. Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. Genre Analysis
print("\n" + "="*60)
print("GENRE ANALYSIS")
print("="*60)
genre_counts = {}
for genres in df["genres"].dropna():
    for g in genres.split("|"):
        genre_counts[g] = genre_counts.get(g, 0) + 1

genre_df = pd.DataFrame(list(genre_counts.items()), columns=["Genre", "Count"])
genre_df = genre_df.sort_values("Count", ascending=False)
print(genre_df.head(10).to_string(index=False))

# 5. Country Analysis
print("\n" + "="*60)
print("TOP COUNTRIES")
print("="*60)
print(df["country"].value_counts().head(10).to_string())

# 6. Rating Distribution
print("\n" + "="*60)
print("RATING STATISTICS")
print("="*60)
print(f"Mean IMDb Score: {df['imdb_score'].mean():.2f}")
print(f"Median IMDb Score: {df['imdb_score'].median():.2f}")
print(f"Std IMDb Score: {df['imdb_score'].std():.2f}")
print(f"Movies with rating > 8.0: {(df['imdb_score'] > 8.0).sum()} ({(df['imdb_score'] > 8.0).mean()*100:.1f}%)")

# 7. Year Trends
print("\n" + "="*60)
print("YEAR TRENDS")
print("="*60)
yearly = df.groupby("release_year").agg({
    "imdb_score": "mean",
    "title": "count",
    "budget": "mean"
}).round(2)
print(yearly.tail(10).to_string())

# 8. Director Analysis
print("\n" + "="*60)
print("TOP DIRECTORS (by average rating, min 3 movies)")
print("="*60)
director_stats = df.groupby("director").agg({
    "imdb_score": ["mean", "count"],
    "title": "count"
}).round(2)
director_stats.columns = ["Avg Rating", "Count", "Movies"]
director_stats = director_stats[director_stats["Count"] >= 3].sort_values("Avg Rating", ascending=False)
print(director_stats.head(10).to_string())

# 9. Generate and save plots
print("\n" + "="*60)
print("GENERATING PLOTS")
print("="*60)

fig = plot_genre_distribution(df)
pio.write_image(fig, "../models/eda_genre_dist.png", width=800, height=600, scale=2)
print("  ✓ Genre distribution saved")

fig = plot_top_countries(df)
pio.write_image(fig, "../models/eda_top_countries.png", width=800, height=600, scale=2)
print("  ✓ Top countries saved")

fig = plot_release_years(df)
pio.write_image(fig, "../models/eda_release_years.png", width=800, height=500, scale=2)
print("  ✓ Release years saved")

fig = plot_rating_vs_duration(df)
pio.write_image(fig, "../models/eda_rating_duration.png", width=800, height=600, scale=2)
print("  ✓ Rating vs duration saved")

fig = plot_correlation_heatmap(df)
pio.write_image(fig, "../models/eda_correlation.png", width=800, height=700, scale=2)
print("  ✓ Correlation heatmap saved")

fig = plot_sunburst_country_genre(df)
pio.write_image(fig, "../models/eda_sunburst.png", width=800, height=700, scale=2)
print("  ✓ Sunburst chart saved")

fig = plot_treemap_categories(df)
pio.write_image(fig, "../models/eda_treemap.png", width=800, height=600, scale=2)
print("  ✓ Treemap saved")

print("\n✅ EDA complete! All plots saved to ../models/")
