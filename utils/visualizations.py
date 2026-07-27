"""
Interactive Plotly Visualizations
"""
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

def plot_genre_distribution(df):
    genre_counts = {}
    for genres in df["genres"].dropna():
        for g in genres.split("|"):
            genre_counts[g] = genre_counts.get(g, 0) + 1
    genre_df = pd.DataFrame(list(genre_counts.items()), columns=["Genre", "Count"])
    genre_df = genre_df.sort_values("Count", ascending=False).head(12)
    fig = px.pie(genre_df, values="Count", names="Genre", hole=0.4,
                 title="Genre Distribution", color_discrete_sequence=px.colors.sequential.Plasma)
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"))
    return fig

def plot_top_countries(df, top_n=10):
    country_counts = df["country"].value_counts().head(top_n).reset_index()
    country_counts.columns = ["Country", "Count"]
    fig = px.bar(country_counts, x="Count", y="Country", orientation="h",
                 title=f"Top {top_n} Countries by Movie Count", color="Count", color_continuous_scale="Viridis")
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", yaxis=dict(categoryorder="total ascending"),
                      font=dict(color="white"))
    return fig

def plot_rating_vs_duration(df):
    fig = px.scatter(df, x="duration_minutes", y="imdb_score", 
                     color="popularity", size="vote_count",
                     hover_data=["title", "genres", "release_year"],
                     title="IMDb Rating vs Duration", color_continuous_scale="Plasma")
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"))
    return fig

def plot_release_years(df):
    fig = px.histogram(df, x="release_year", nbins=30, title="Movies by Release Year",
                       color_discrete_sequence=["#636EFA"])
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"), bargap=0.1)
    return fig

def plot_correlation_heatmap(df):
    numeric_cols = ["imdb_score", "popularity", "vote_count", "duration_minutes",
                    "release_year", "budget", "revenue"]
    corr = df[numeric_cols].corr()
    fig = px.imshow(corr, text_auto=".2f", aspect="auto", title="Feature Correlation Matrix",
                    color_continuous_scale="RdBu_r", zmin=-1, zmax=1)
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"))
    return fig

def plot_rating_gauge(value):
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta", value=value,
        domain={"x": [0, 1], "y": [0, 1]},
        title={"text": "Predicted IMDb Rating", "font": {"size": 24, "color": "white"}},
        number={"font": {"size": 48, "color": "white"}},
        delta={"reference": 6.5, "increasing": {"color": "#00ff88"}},
        gauge={
            "axis": {"range": [0, 10], "tickwidth": 1, "tickcolor": "white"},
            "bar": {"color": "#636EFA"}, "bgcolor": "rgba(0,0,0,0)",
            "borderwidth": 2, "bordercolor": "white",
            "steps": [
                {"range": [0, 4], "color": "rgba(255,0,0,0.2)"},
                {"range": [4, 6], "color": "rgba(255,165,0,0.2)"},
                {"range": [6, 8], "color": "rgba(0,255,0,0.2)"},
                {"range": [8, 10], "color": "rgba(0,128,0,0.3)"}
            ],
            "threshold": {"line": {"color": "red", "width": 4}, "thickness": 0.75, "value": 8.0}
        }
    ))
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"), height=350)
    return fig

def plot_feature_importance(coefficients, feature_names, top_n=15):
    coef_df = pd.DataFrame({"Feature": feature_names, "Coefficient": coefficients})
    coef_df["Abs_Coef"] = coef_df["Coefficient"].abs()
    coef_df = coef_df.sort_values("Abs_Coef", ascending=False).head(top_n)
    colors = ["#00ff88" if c > 0 else "#ff4757" for c in coef_df["Coefficient"]]
    fig = go.Figure(go.Bar(x=coef_df["Coefficient"], y=coef_df["Feature"],
                           orientation="h", marker_color=colors))
    fig.update_layout(title="Feature Importance (Linear Regression Coefficients)",
                      template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"),
                      yaxis=dict(categoryorder="total ascending"), height=500)
    return fig

def plot_actual_vs_predicted(y_true, y_pred):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=y_true, y=y_pred, mode="markers",
                             marker=dict(color="#636EFA", size=6, opacity=0.6), name="Predictions"))
    fig.add_trace(go.Scatter(x=[0, 10], y=[0, 10], mode="lines",
                             line=dict(color="red", dash="dash"), name="Perfect Prediction"))
    fig.update_layout(title="Actual vs Predicted Ratings", xaxis_title="Actual IMDb Score",
                      yaxis_title="Predicted IMDb Score", template="plotly_dark",
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"))
    return fig

def plot_residuals(y_true, y_pred):
    residuals = y_true - y_pred
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=y_pred, y=residuals, mode="markers",
                             marker=dict(color="#00d2ff", size=6, opacity=0.6)))
    fig.add_hline(y=0, line_dash="dash", line_color="red")
    fig.update_layout(title="Residual Plot", xaxis_title="Predicted IMDb Score",
                      yaxis_title="Residuals", template="plotly_dark",
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"))
    return fig

def plot_sunburst_country_genre(df):
    data = []
    for _, row in df.iterrows():
        for genre in row["genres"].split("|"):
            data.append({"country": row["country"], "genre": genre, "count": 1})
    hierarchy = pd.DataFrame(data).groupby(["country", "genre"]).size().reset_index(name="count")
    top_countries = hierarchy.groupby("country")["count"].sum().nlargest(8).index
    hierarchy = hierarchy[hierarchy["country"].isin(top_countries)]
    fig = px.sunburst(hierarchy, path=["country", "genre"], values="count",
                      title="Movies by Country and Genre", color="count", color_continuous_scale="Plasma")
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"), height=500)
    return fig

def plot_treemap_categories(df):
    df["primary_genre"] = df["genres"].str.split("|").str[0]
    genre_stats = df.groupby("primary_genre").agg({
        "imdb_score": "mean", "popularity": "mean", "title": "count"
    }).reset_index()
    genre_stats.columns = ["Genre", "Avg Rating", "Avg Popularity", "Count"]
    fig = px.treemap(genre_stats, path=["Genre"], values="Count",
                     color="Avg Rating", color_continuous_scale="RdYlGn",
                     title="Movies by Genre (Color = Avg Rating)")
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)",
                      plot_bgcolor="rgba(0,0,0,0)", font=dict(color="white"), height=450)
    return fig
