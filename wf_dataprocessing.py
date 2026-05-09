"""
wf_dataprocessing.py
--------------------
Loads raw DJ set track data, applies data munging transformations,
and saves a cleaned dataset to data_processed/.

Transformations applied:
  1. Type coercion  — ensures numeric columns are numeric
  2. Drop missing   — removes rows missing key fields
  3. Deduplication  — removes duplicate Spotify track IDs
  4. BPM filtering  — removes tracks outside realistic DJ range (60–200 BPM)

Output:
    data_processed/dj_set_tracks_processed.csv
"""

import os
import pandas as pd

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(BASE_DIR, "data_original", "dj_set_tracks.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "data_processed")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "dj_set_tracks_processed.csv")

# ---------------------------------------------------------------------------
# Column definitions
# ---------------------------------------------------------------------------
QUANTITATIVE_COLS = ["bpm", "energy", "danceability", "loudness", "valence", "instrumentalness"]
REQUIRED_COLS = ["track_name", "artist_name"] + QUANTITATIVE_COLS


def load_data(path):
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Raw data file not found: {path}\n"
            "Run wf_datagen.py first to generate it."
        )
    df = pd.read_csv(path, encoding="utf-8")
    print(f"Loaded {len(df)} records.")
    return df


def fix_types(df):
    """Coerce numeric columns to proper types."""
    for col in QUANTITATIVE_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["time_signature"] = df["time_signature"].astype(str)
    return df


def drop_missing(df):
    """Drop rows that are missing values in required columns."""
    before = len(df)
    df = df.dropna(subset=REQUIRED_COLS)
    dropped = before - len(df)
    if dropped:
        print(f"  Dropped {dropped} rows with missing values in required columns.")
    return df


def deduplicate(df):
    """Remove duplicate entries based on Spotify track ID."""
    before = len(df)
    df = df.drop_duplicates(subset=["spotify_track_id"])
    dropped = before - len(df)
    if dropped:
        print(f"  Removed {dropped} duplicate tracks (same Spotify ID).")
    return df


def filter_bpm(df):
    """
    Remove tracks with BPM outside the realistic DJ range of 60–200.
    BPM values outside this range are likely detection errors from Spotify.
    This does not change the semantics of the data since no real DJ set track
    falls outside this window; it only removes erroneous entries.
    """
    before = len(df)
    df = df[(df["bpm"] >= 60) & (df["bpm"] <= 200)]
    dropped = before - len(df)
    if dropped:
        print(f"  Removed {dropped} rows with BPM outside 60–200 (likely Spotify detection errors).")
    return df


def process(df):
    print("\nApplying transformations:")
    df = fix_types(df)
    df = drop_missing(df)
    df = deduplicate(df)
    df = filter_bpm(df)
    return df


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = load_data(INPUT_FILE)
    df = process(df)
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")
    print(f"\nProcessed dataset: {len(df)} records saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
