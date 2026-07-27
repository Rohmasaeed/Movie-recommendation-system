"""
Movie Dataset Generator
Generates a realistic synthetic movie dataset for the recommendation system.
"""
import pandas as pd
import numpy as np
import random

def generate_movie_dataset(n_movies=5000, seed=42):
    np.random.seed(seed)
    random.seed(seed)

    genres_pool = [
        "Action", "Adventure", "Animation", "Comedy", "Crime", "Documentary",
        "Drama", "Family", "Fantasy", "History", "Horror", "Music", "Mystery",
        "Romance", "Science Fiction", "Thriller", "War", "Western"
    ]
    countries_pool = [
        "United States", "United Kingdom", "India", "France", "Germany",
        "Japan", "South Korea", "Canada", "Australia", "Spain", "Italy",
        "Mexico", "Brazil", "China", "Russia", "Sweden", "Denmark", "Netherlands"
    ]
    languages_pool = ["English", "Hindi", "French", "Spanish", "Japanese", 
                      "Korean", "German", "Italian", "Mandarin", "Russian"]
    directors_pool = [
        "Christopher Nolan", "Steven Spielberg", "Martin Scorsese", "Quentin Tarantino",
        "James Cameron", "Ridley Scott", "David Fincher", "Wes Anderson", "Greta Gerwig",
        "Jordan Peele", "Bong Joon-ho", "Denis Villeneuve", "Taika Waititi", "Ryan Coogler",
        "Patty Jenkins", "Guillermo del Toro", "Alfonso Cuaron", "Spike Lee", "Sofia Coppola",
        "Ava DuVernay", "Damien Chazelle", "Rian Johnson", "Matt Reeves", "Chloe Zhao",
        "Robert Eggers", "Ari Aster", "Emerald Fennell", "Celine Sciamma", "Lee Isaac Chung"
    ]
    prefix = ["The", "A", "Dark", "Lost", "Eternal", "Hidden", "Silent", "Golden",
              "Last", "First", "Secret", "Wild", "Broken", "Infinite", "Shadow",
              "Rising", "Falling", "True", "False", "Deep", "High", "Cold", "Burning"]
    noun = ["Knight", "Dream", "Empire", "Heart", "World", "Game", "War", "Love",
            "Night", "Day", "Star", "Sky", "Ocean", "Mountain", "City", "Road",
            "Story", "Legend", "Future", "Past", "Memory", "Shadow", "Light", "Fire",
            "Wind", "Rain", "Snow", "Garden", "House", "Room", "Voice", "Song"]
    suffix = ["Returns", "Begins", "Ends", "Forever", "Again", "Together", "Apart",
              "Rising", "Falling", "Unleashed", "Reborn", "Legacy", "Chronicles",
              "Awakening", "Redemption", "Requiem", "Odyssey", "Saga", "Tale"]

    data = []
    for i in range(n_movies):
        title_parts = [random.choice(prefix), random.choice(noun)]
        if random.random() > 0.6:
            title_parts.append(random.choice(suffix))
        title = " ".join(title_parts)

        year = random.randint(1980, 2024)
        duration = int(np.random.normal(110, 25))
        duration = max(45, min(240, duration))

        n_genres = random.choices([1, 2, 3], weights=[0.3, 0.5, 0.2])[0]
        genres = "|".join(sorted(random.sample(genres_pool, n_genres)))

        country = random.choice(countries_pool)
        language = random.choice(languages_pool)
        director = random.choice(directors_pool)

        base_budget = np.random.lognormal(16, 1.2)
        if any(g in genres for g in ["Action", "Adventure", "Science Fiction"]):
            base_budget *= 1.5
        budget = int(base_budget)
        revenue_multiplier = np.random.lognormal(0, 0.8)
        if year > 2010:
            revenue_multiplier *= 1.3
        revenue = int(budget * revenue_multiplier)

        popularity = min(np.random.exponential(15) + 5, 300)
        vote_count = int(np.random.exponential(2000) + 100)

        base_rating = np.random.beta(5, 2) * 5 + 2
        if "Documentary" in genres:
            base_rating += 0.3
        if vote_count > 5000:
            base_rating += 0.2
        if duration > 150:
            base_rating += 0.15
        if year > 2015:
            base_rating -= 0.1
        top_directors = ["Christopher Nolan", "Bong Joon-ho", "Denis Villeneuve", 
                        "Martin Scorsese", "Quentin Tarantino", "Alfonso Cuaron"]
        if director in top_directors:
            base_rating += 0.4

        imdb_score = round(min(9.5, max(1.0, base_rating + np.random.normal(0, 0.3))), 1)
        movie_type = random.choices(["Movie", "TV Movie"], weights=[0.95, 0.05])[0]

        data.append({
            "movie_id": i + 1,
            "title": title,
            "genres": genres,
            "release_year": year,
            "duration_minutes": duration,
            "country": country,
            "language": language,
            "director": director,
            "budget": budget,
            "revenue": revenue,
            "popularity": round(popularity, 2),
            "vote_count": vote_count,
            "imdb_score": imdb_score,
            "movie_type": movie_type,
            "description": f"A {genres.split(chr(124))[0].lower()} film about {random.choice(noun).lower()} and {random.choice(noun).lower()}."
        })

    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_movie_dataset(5000)
    df.to_csv("data/movies.csv", index=False)
    print(f"Generated {len(df)} movies")
    print(df.head())
    print(f"\nIMDb Score distribution:")
    print(df["imdb_score"].describe())
