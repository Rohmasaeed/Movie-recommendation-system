#  Cinematic Intelligence & Recommendation Platform

An end-to-end multi-page Data Science and Machine Learning web application built with **Python** and **Streamlit**, featuring a custom glassmorphic UI. This platform bridges the gap between predictive analytics, content recommendation, and real-world studio financial decision-making.

---

## 🌟 Key Features

* ** Smart Recommendation Engine:** Combines similarity matrices and TMDB API integration to deliver personalized movie matches complete with genres, ratings, and dynamic visual styling.
* ** Model Insights & Diagnostics:** Provides transparent pipeline performance metrics, feature importance tracking, cross-validation scores ($R^2 = 0.895$), learning curves, and residual error distributions.
* ** Executive ROI Studio:** An interactive financial simulation tool enabling stakeholders to forecast box office revenues, project ROI percentages, and evaluate risk levels based on production budgets and runtimes.
* **Exploratory Data Analysis:** Interactive dashboards highlighting dataset trends, distributions, and rating predictions.

---

## 🛠️ Tech Stack & Libraries

* **Language:** Python
* **Web Framework:** Streamlit (Multi-page architecture)
* **Data Processing & ML:** Pandas, NumPy, Scikit-Learn
* **Deployment & Serialization:** Pickle, REST APIs (TMDB)
* **Styling:** Custom CSS (Glassmorphic design system)

---

## 🚀 Project Structure

```text
MOVIE-RECOMMENDATION-SYSTEM/
├── data/
│   ├── generate_data.py
│   └── movies.csv
├── models/
│   ├── learning_curve.png
│   ├── linear_regression.pkl
│   └── preprocessor.pkl
├── notebooks/
│   ├── EDA.py
│   └── Model.py
├── pages/
│   ├── 1_Dashboard.py
│   ├── 2_Predict.py
│   ├── 3_Recommendations.py
│   ├── 4_Model_Insights.py
│   └── 5_business_impact.py
├── utils/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── recommend.py
│   ├── styles.py
│   └── visualizations.py
├── app.py
├── create_pickle.py
├── movies_list.pkl
├── similarity.pkl
├── README.md
└── requirements.txt
## ⚙️ Installation & Running Locally

Follow these steps to set up and run the project on your local machine:

1. **Open your terminal** and navigate to the project root directory:
   ```bash
   cd MOVIE-RECOMMENDATION-SYSTEM
2. **Install the required dependencies using pip:**
   pip install -r requirements.txt
3.**Launch the Streamlit application:**
   streamlit run app.py
