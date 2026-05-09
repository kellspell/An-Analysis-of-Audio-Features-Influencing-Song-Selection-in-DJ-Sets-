"""
wf_visualization.py
-------------------
Reads the processed DJ set dataset and produces:
  - Summary statistics       → data_processed/summary.txt
  - Pairwise correlations    → data_processed/correlations.txt
  - Scatter plots (pairs)    → visuals/scatter_*.png
  - Key distribution hist    → visuals/histogram_key.png
  - Artist frequency hist    → visuals/histogram_artist.png

Must be run after wf_dataprocessing.py has generated the processed CSV.
"""

import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend; works without a display
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(BASE_DIR, "data_processed", "dj_set_tracks_processed.csv")
SUMMARY_FILE = os.path.join(BASE_DIR, "data_processed", "summary.txt")
CORRELATIONS_FILE = os.path.join(BASE_DIR, "data_processed", "correlations.txt")
VISUALS_DIR = os.path.join(BASE_DIR, "visuals")

# ---------------------------------------------------------------------------
# Feature definitions (must be meaningful for the problem domain)
# ---------------------------------------------------------------------------
# Quantitative: BPM (tempo), Energy (0–1), Danceability (0–1)
QUANTITATIVE_FEATURES = ["bpm", "energy", "danceability"]

# Qualitative: Musical Key, Artist Name
QUALITATIVE_FEATURES = ["key", "artist_name"]

TOP_ARTISTS = 20  # Number of artists shown in the artist histogram


def load_data(path):
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Processed data not found: {path}\n"
            "Run wf_dataprocessing.py first."
        )
    df = pd.read_csv(path, encoding="utf-8")
    print(f"Loaded {len(df)} processed records.")
    return df


# ---------------------------------------------------------------------------
# Summary statistics
# ---------------------------------------------------------------------------
def compute_summary_statistics(df):
    lines = ["=" * 50, "SUMMARY STATISTICS", "=" * 50, ""]

    lines.append("--- Quantitative Features (min / max / median) ---")
    for col in QUANTITATIVE_FEATURES:
        lines.append(f"\n  {col.upper()}:")
        lines.append(f"    Min:    {df[col].min():.4f}")
        lines.append(f"    Max:    {df[col].max():.4f}")
        lines.append(f"    Median: {df[col].median():.4f}")

    lines.append("\n--- Qualitative Features ---")
    for col in QUALITATIVE_FEATURES:
        counts = df[col].value_counts()
        lines.append(f"\n  {col.upper()}:")
        lines.append(f"    Number of categories:  {len(counts)}")
        lines.append(f"    Most frequent:         {counts.idxmax()} ({counts.max()} occurrences)")
        lines.append(f"    Least frequent:        {counts.idxmin()} ({counts.min()} occurrences)")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Pairwise correlations
# ---------------------------------------------------------------------------
def compute_correlations(df):
    corr = df[QUANTITATIVE_FEATURES].corr()
    lines = ["=" * 50, "PAIRWISE CORRELATION COEFFICIENTS", "=" * 50, ""]
    lines.append("(Only quantitative features are included.)\n")

    # Print upper triangle only (avoids redundant information)
    cols = QUANTITATIVE_FEATURES
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            val = corr.loc[cols[i], cols[j]]
            lines.append(f"  {cols[i].upper()} vs {cols[j].upper()}: {val:.4f}")

    lines.append("\nFull correlation matrix:\n")
    lines.append(corr.to_string())
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Visualizations
# ---------------------------------------------------------------------------
def save_scatter_plots(df):
    """
    Creates scatter plots for all pairs of quantitative features.
    Three plots: BPM vs Energy, BPM vs Danceability, Energy vs Danceability.
    """
    pairs = [
        ("bpm", "energy"),
        ("bpm", "danceability"),
        ("energy", "danceability"),
    ]
    for x_col, y_col in pairs:
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.scatter(
            df[x_col], df[y_col],
            alpha=0.4, s=15, color="steelblue", edgecolors="none"
        )
        ax.set_xlabel(x_col.upper(), fontsize=12)
        ax.set_ylabel(y_col.upper(), fontsize=12)
        ax.set_title(f"{x_col.upper()} vs {y_col.upper()}", fontsize=14, fontweight="bold")
        ax.grid(True, linestyle="--", alpha=0.4)
        plt.tight_layout()

        filename = os.path.join(VISUALS_DIR, f"scatter_{x_col}_vs_{y_col}.png")
        fig.savefig(filename, dpi=150)
        plt.close(fig)
        print(f"  Saved: {filename}")


def save_key_histogram(df):
    """
    Creates a histogram of the distribution of musical keys across all DJ set tracks.
    Qualitative feature: key (e.g., A Minor, C Major).
    """
    counts = df["key"].value_counts().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(13, 6))
    ax.bar(counts.index, counts.values, color="coral", edgecolor="white", linewidth=0.5)
    ax.set_xlabel("Musical Key", fontsize=12)
    ax.set_ylabel("Number of Tracks", fontsize=12)
    ax.set_title("Distribution of Musical Keys in DJ Sets", fontsize=14, fontweight="bold")
    plt.xticks(rotation=45, ha="right", fontsize=9)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()

    filename = os.path.join(VISUALS_DIR, "histogram_key.png")
    fig.savefig(filename, dpi=150)
    plt.close(fig)
    print(f"  Saved: {filename}")


def save_artist_histogram(df):
    """
    Creates a histogram of the top artists by track count in the dataset.
    Qualitative feature: artist_name.
    """
    counts = df["artist_name"].value_counts().head(TOP_ARTISTS)
    fig, ax = plt.subplots(figsize=(13, 6))
    ax.bar(counts.index, counts.values, color="mediumpurple", edgecolor="white", linewidth=0.5)
    ax.set_xlabel("Artist", fontsize=12)
    ax.set_ylabel("Number of Tracks", fontsize=12)
    ax.set_title(
        f"Top {TOP_ARTISTS} Artists by Track Count in DJ Sets",
        fontsize=14, fontweight="bold"
    )
    plt.xticks(rotation=45, ha="right", fontsize=9)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()

    filename = os.path.join(VISUALS_DIR, "histogram_artist.png")
    fig.savefig(filename, dpi=150)
    plt.close(fig)
    print(f"  Saved: {filename}")


def main():
    os.makedirs(VISUALS_DIR, exist_ok=True)
    df = load_data(INPUT_FILE)

    print("\nComputing summary statistics...")
    summary = compute_summary_statistics(df)
    with open(SUMMARY_FILE, "w", encoding="utf-8") as f:
        f.write(summary)
    print(f"  Saved: {SUMMARY_FILE}")

    print("\nComputing pairwise correlations...")
    correlations = compute_correlations(df)
    with open(CORRELATIONS_FILE, "w", encoding="utf-8") as f:
        f.write(correlations)
    print(f"  Saved: {CORRELATIONS_FILE}")

    print("\nGenerating visualizations...")
    save_scatter_plots(df)
    save_key_histogram(df)
    save_artist_histogram(df)

    print("\nAll outputs generated successfully.")


if __name__ == "__main__":
    main()
