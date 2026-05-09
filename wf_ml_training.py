"""
wf_ml_training.py
-----------------
Constructs and saves ML models that predict DJ set genre (playlist_id)
from audio features (bpm, energy, danceability, loudness, valence,
instrumentalness).

Models produced
---------------
  baseline_model.pkl  — KNN k=1 using only energy and bpm (2 features)
  main_model.pkl      — Random Forest using all 6 audio features
  knn_k5_model.pkl    — KNN k=5 using all 6 audio features (alternative)
  logistic_model.pkl  — Logistic Regression all 6 features (alternative)

Each file is a pickle of {"model": Pipeline, "features": list[str], "name": str}.
Running this file as __main__ assumes wf_ml_evaluation.py has already written
X_train.csv / y_train.csv to data_processed/.
"""

import os
import pickle

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data_processed")
MODELS_DIR = os.path.join(BASE_DIR, "models")

# ---------------------------------------------------------------------------
# Feature sets
# ---------------------------------------------------------------------------
BASELINE_FEATURES = ["energy", "bpm"]
ALL_FEATURES = ["bpm", "energy", "danceability", "loudness", "valence", "instrumentalness"]
TARGET = "playlist_id"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _save(bundle: dict, filename: str) -> str:
    """Pickle a model bundle and return its path."""
    os.makedirs(MODELS_DIR, exist_ok=True)
    path = os.path.join(MODELS_DIR, filename)
    with open(path, "wb") as fh:
        pickle.dump(bundle, fh)
    print(f"  Saved → {path}")
    return path


# ---------------------------------------------------------------------------
# Model constructors
# ---------------------------------------------------------------------------
def train_baseline(X_train: pd.DataFrame, y_train: pd.Series) -> Pipeline:
    """
    Baseline: KNN k=1 restricted to energy and bpm only.
    Lower complexity (2 features, no ensemble) — serves as a simple competitor.
    """
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("knn", KNeighborsClassifier(n_neighbors=1)),
    ])
    pipe.fit(X_train[BASELINE_FEATURES], y_train)
    _save({"model": pipe, "features": BASELINE_FEATURES, "name": "Baseline KNN k=1"},
          "baseline_model.pkl")
    return pipe


def train_main_model(X_train: pd.DataFrame, y_train: pd.Series) -> Pipeline:
    """
    Main model: Random Forest (100 trees) using all 6 audio features.
    """
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("rf", RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)),
    ])
    pipe.fit(X_train[ALL_FEATURES], y_train)
    _save({"model": pipe, "features": ALL_FEATURES, "name": "Random Forest n=100"},
          "main_model.pkl")
    return pipe


def train_knn_k5(X_train: pd.DataFrame, y_train: pd.Series) -> Pipeline:
    """
    Alternative 2: KNN k=5 using all 6 audio features.
    Increases k to reduce sensitivity to noise.
    """
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("knn", KNeighborsClassifier(n_neighbors=5)),
    ])
    pipe.fit(X_train[ALL_FEATURES], y_train)
    _save({"model": pipe, "features": ALL_FEATURES, "name": "KNN k=5"},
          "knn_k5_model.pkl")
    return pipe


def train_logistic(X_train: pd.DataFrame, y_train: pd.Series) -> Pipeline:
    """
    Alternative 3: Multinomial Logistic Regression using all 6 audio features.
    Linear model — provides interpretable class boundaries.
    """
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("lr", LogisticRegression(max_iter=1000, random_state=42, n_jobs=-1)),
    ])
    pipe.fit(X_train[ALL_FEATURES], y_train)
    _save({"model": pipe, "features": ALL_FEATURES, "name": "Logistic Regression"},
          "logistic_model.pkl")
    return pipe


# ---------------------------------------------------------------------------
# main — standalone entry point (assumes splits already saved by wf_ml_evaluation)
# ---------------------------------------------------------------------------
def main():
    X_train = pd.read_csv(os.path.join(DATA_DIR, "X_train.csv"))
    y_train = pd.read_csv(os.path.join(DATA_DIR, "y_train.csv")).squeeze()

    print("Training baseline (KNN k=1, 2 features)...")
    train_baseline(X_train, y_train)

    print("Training main model (Random Forest, 6 features)...")
    train_main_model(X_train, y_train)

    print("Training alternative: KNN k=5 (6 features)...")
    train_knn_k5(X_train, y_train)

    print("Training alternative: Logistic Regression (6 features)...")
    train_logistic(X_train, y_train)

    print("\nAll models saved to:", MODELS_DIR)


if __name__ == "__main__":
    main()
