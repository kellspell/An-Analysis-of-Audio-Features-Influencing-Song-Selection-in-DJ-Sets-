
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------------------------
# Genres to keep — these are the genres most relevant to DJ sets
# ---------------------------------------------------------------------------
DJ_GENRES = [
    "techno", "tech-house", "electronic", "electro", "dance",
    "edm", "trance", "progressive-house", "house", "deep-house",
    "minimal-techno", "detroit-techno", "chicago-house",
    "ambient", "hardstyle", "hardcore", "industrial",
    "club", "rave",
]

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
SOURCE_FILE = os.path.join(BASE_DIR, "Dataset", "dataset.csv")
OUTPUT_DIR  = os.path.join(BASE_DIR, "data_original")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "dj_set_tracks.csv")

# ---------------------------------------------------------------------------
# Column mapping  (Kaggle dataset → our project columns)
# ---------------------------------------------------------------------------
RENAME_MAP = {
    "track_name":   "track_name",
    "artists":      "artist_name",
    "tempo":        "bpm",
    "energy":       "energy",
    "danceability": "danceability",
    "loudness":     "loudness",
    "valence":      "valence",
    "instrumentalness": "instrumentalness",
    "time_signature":   "time_signature",
    "track_genre":  "playlist_name",
    "track_id":     "spotify_track_id",
}

KEY_NAMES  = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
MODE_NAMES = {0: "Minor", 1: "Major"}


def decode_key(key_int, mode_int):
    try:
        key_int  = int(key_int)
        mode_int = int(mode_int)
    except (ValueError, TypeError):
        return "Unknown"
    if key_int == -1:
        return "Unknown"
    return f"{KEY_NAMES[key_int]} {MODE_NAMES.get(mode_int, '')}".strip()


def main():
    if not os.path.exists(SOURCE_FILE):
        raise FileNotFoundError(
            f"Dataset not found at: {SOURCE_FILE}\n\n"
            "Please download it manually:\n"
            "  1. Visit https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset\n"
            "  2. Click Download and unzip\n"
            "  3. Place 'dataset.csv' inside the data_original/ folder\n"
            "  4. Run this script again."
        )

    print(f"Loading dataset from {SOURCE_FILE} ...")
    df = pd.read_csv(SOURCE_FILE, encoding="utf-8")
    print(f"  Total records: {len(df)}")

    # Filter to DJ-relevant genres
    genre_col = "track_genre"
    if genre_col not in df.columns:
        raise KeyError(
            f"Expected column '{genre_col}' not found. "
            f"Columns available: {list(df.columns)}"
        )

    mask = df[genre_col].str.lower().isin([g.lower() for g in DJ_GENRES])
    df = df[mask].copy()
    print(f"  Records after genre filter ({len(DJ_GENRES)} genres): {len(df)}")

    # Decode key + mode into human-readable string
    df["key_decoded"] = df.apply(
        lambda r: decode_key(r.get("key", -1), r.get("mode", -1)), axis=1
    )

    # Round BPM
    df["tempo"] = df["tempo"].round(2)

    # Select and rename columns
    keep = list(RENAME_MAP.keys()) + ["key_decoded"]
    keep = [c for c in keep if c in df.columns]
    df = df[keep].rename(columns=RENAME_MAP)

    # Drop the raw key column if still present; replace with decoded version
    if "key_decoded" in df.columns:
        df = df.rename(columns={"key_decoded": "key"})
    if "key" in df.columns and df.columns.tolist().count("key") > 1:
        # keep only the decoded one
        df = df.loc[:, ~df.columns.duplicated(keep="last")]

    # Add placeholder playlist_id column (genre name serves as the grouping)
    df.insert(0, "playlist_id", df["playlist_name"])

    # Drop duplicates and missing values
    df = df.drop_duplicates(subset=["spotify_track_id"])
    df = df.dropna(subset=["track_name", "artist_name", "bpm", "energy", "danceability"])

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

    print(f"\nDone. {len(df)} DJ-relevant tracks saved to:\n  {OUTPUT_FILE}")
    print(f"\nGenres included: {sorted(df['playlist_name'].unique().tolist())}")


if __name__ == "__main__":
    main()
