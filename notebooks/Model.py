"""
Model Training Pipeline
Train Linear Regression, Decision Tree, and Random Forest for comparison.
Save the best model for the dashboard.
"""
import sys
sys.path.append("..")

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, learning_curve
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import joblib
import matplotlib.pyplot as plt

from utils.preprocessing import MovieDataPreprocessor

# 1. Load Data
print("Loading movie dataset...")
df = pd.read_csv("../data/movies.csv")
print(f"Dataset shape: {df.shape}")

# 2. Preprocess
print("\nPreprocessing data...")
preprocessor = MovieDataPreprocessor()
X, y, df_clean = preprocessor.prepare_features(df, fit=True)
print(f"Features shape: {X.shape}")
print(f"Target shape: {y.shape}")

# 3. Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"\nTrain size: {X_train.shape[0]}, Test size: {X_test.shape[0]}")

# 4. Train Multiple Models
models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(max_depth=10, random_state=42),
    "Random Forest": RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
}

results = []
print("\nTraining models...")
for name, model in models.items():
    print(f"  Training {name}...")
    model.fit(X_train, y_train)

    # Predictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)

    # Metrics
    results.append({
        "Model": name,
        "R² Score": round(r2_score(y_test, y_pred_test), 4),
        "MAE": round(mean_absolute_error(y_test, y_pred_test), 4),
        "RMSE": round(np.sqrt(mean_squared_error(y_test, y_pred_test)), 4),
        "Train R²": round(r2_score(y_train, y_pred_train), 4)
    })

    # Cross-validation
    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring="r2")
    print(f"    CV R²: {cv_scores.mean():.4f} (+/- {cv_scores.std()*2:.4f})")

results_df = pd.DataFrame(results)
print("\n" + "="*60)
print("MODEL COMPARISON RESULTS")
print("="*60)
print(results_df.to_string(index=False))
print("="*60)

# 5. Select Best Model (Linear Regression for interpretability)
best_model = models["Linear Regression"]
print("\nSelected Model: Linear Regression (best for interpretability & portfolio)")

# 6. Feature Importance (Coefficients)
feature_names = (preprocessor.numeric_features + 
                list(preprocessor.preprocessor.named_transformers_["cat"].get_feature_names_out(preprocessor.categorical_features)) +
                ["profit", "roi", "log_budget", "log_revenue", "log_vote_count", 
                 "movie_age", "is_recent", "is_high_budget", "is_top_director"] +
                [f"genre_{g}" for g in preprocessor.genre_cols])

coefficients = best_model.coef_
coef_df = pd.DataFrame({"Feature": feature_names, "Coefficient": coefficients})
coef_df["Abs_Coef"] = coef_df["Coefficient"].abs()
coef_df = coef_df.sort_values("Abs_Coef", ascending=False)
print("\nTop 10 Most Important Features:")
print(coef_df.head(10).to_string(index=False))

# 7. Save Model & Preprocessor
joblib.dump(best_model, "../models/linear_regression.pkl")
preprocessor.save("../models/preprocessor.pkl")
print("\nModel and preprocessor saved to ../models/")

# 8. Learning Curve
print("\nGenerating learning curve...")
train_sizes, train_scores, test_scores = learning_curve(
    best_model, X, y, cv=5, scoring="r2", 
    train_sizes=np.linspace(0.1, 1.0, 10), random_state=42
)

plt.figure(figsize=(10, 6))
plt.plot(train_sizes, train_scores.mean(axis=1), "o-", color="blue", label="Training Score")
plt.plot(train_sizes, test_scores.mean(axis=1), "o-", color="green", label="Cross-Validation Score")
plt.fill_between(train_sizes, train_scores.mean(axis=1) - train_scores.std(axis=1),
                 train_scores.mean(axis=1) + train_scores.std(axis=1), alpha=0.1, color="blue")
plt.fill_between(train_sizes, test_scores.mean(axis=1) - test_scores.std(axis=1),
                 test_scores.mean(axis=1) + test_scores.std(axis=1), alpha=0.1, color="green")
plt.xlabel("Training Set Size")
plt.ylabel("R² Score")
plt.title("Learning Curve - Linear Regression")
plt.legend(loc="best")
plt.grid(True, alpha=0.3)
plt.savefig("../models/learning_curve.png", dpi=150, bbox_inches="tight")
print("Learning curve saved to ../models/learning_curve.png")

print("\n✅ Model training complete!")
