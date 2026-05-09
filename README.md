#### SERX94: Exploratory Data Munging and Visualization
#### An Analysis of Audio Features Influencing Song Selection in DJ Sets
#### Anonymous
#### March 4th, 2026

## Basic Questions
**Dataset Author(s):** maharshipandya (Kaggle), originally sourced from the Spotify Web API

**Dataset Construction Date:** 2023

**Dataset Record Count:** 14,328 records (filtered from 114,000 for DJ-relevant genres: techno, house, electronic, dance, trance, EDM, and related sub-genres)

**Dataset Field Meanings:**
- **playlist_id:** Genre category used as the grouping identifier (e.g., techno, house)
- **track_name:** Title of the song
- **artist_name:** Name of the performing artist
- **bpm:** Tempo of the track in beats per minute
- **key:** Musical key of the track decoded as a human-readable string (e.g., A Minor, C# Major)
- **time_signature:** Rhythmic structure of the track (e.g., 4 = 4/4 time)
- **energy:** Spotify's perceptual measure of intensity and activity, ranging from 0.0 to 1.0
- **danceability:** Spotify's measure of how suitable a track is for dancing, ranging from 0.0 to 1.0
- **loudness:** Overall loudness of the track in decibels (dB)
- **valence:** Musical positivity conveyed by the track, ranging from 0.0 (negative) to 1.0 (positive)
- **instrumentalness:** Likelihood that a track contains no vocals, ranging from 0.0 to 1.0
- **playlist_name:** Genre label of the track (e.g., techno, deep-house, trance)
- **spotify_track_id:** Unique Spotify identifier for the track

**Dataset File Hash(es):** MD5: ab3da34ab67bdfea891fac53e07449c3 (data_original/dj_set_tracks.csv)

## Interpretable Records
### Record 1
**Raw Data:** track_name: "Captain Jack - Short Mix", artist_name: Captain Jack, bpm: 149.88, key: C# Minor, time_signature: 4, energy: 0.999, danceability: 0.667, loudness: -4.375, valence: 0.566, instrumentalness: 0.0000416, playlist_name: techno

**Interpretation:** This is a techno track with an extremely high energy score of 0.999 — essentially the maximum — and a BPM of nearly 150, which sits firmly in the upper range of typical techno sets (usually 130–150 BPM). The 4/4 time signature is standard for electronic dance music, and the C# Minor key gives it a dark, driving feel commonly preferred in techno. The low instrumentalness value indicates the presence of some vocal elements, which is consistent with the "Short Mix" label. This record is highly reasonable for a DJ set context: the combination of extreme energy, fast tempo, and a minor key reflects the kind of track a techno DJ would select to build or sustain crowd intensity.

### Record 2
**Raw Data:** track_name: "Undress Rehearsal", artist_name: Timeflies, bpm: 123.0, key: B Minor, time_signature: 4, energy: 0.652, danceability: 0.953, loudness: -4.159, valence: 0.73, instrumentalness: 0.0, playlist_name: house

**Interpretation:** This is a house track with the highest danceability score in its genre subset (0.953), a moderate energy level of 0.652, and a BPM of 123, which is characteristic of house music (typically 120–130 BPM). The high valence of 0.73 indicates a positive, uplifting mood, which aligns with the feel of house music played at clubs and festivals. The zero instrumentalness confirms it contains vocals, which is common in house. This record is reasonable for the domain: house DJs typically favor tracks that maximize danceability and maintain a positive atmosphere, making this an ideal candidate for a peak-hour set.

## Background Domain Knowledge
DJs at raves, music festivals, and clubs are responsible for more than simply playing songs — they craft an uninterrupted auditory experience that guides the energy and emotion of a crowd over several hours. The art of song selection is central to this craft, and it is shaped by a combination of musical knowledge, crowd reading, and an understanding of how specific audio characteristics interact with human perception and movement.

One of the most important factors in DJ song selection is tempo, measured in beats per minute (BPM). Different genres occupy distinct BPM ranges: house music typically falls between 120 and 130 BPM, techno between 130 and 150, and trance between 128 and 145. DJs use BPM to ensure smooth transitions between tracks, as large tempo mismatches can disrupt the flow of a set and pull dancers out of rhythm. According to Digital DJ Tips, experienced DJs learn to read the crowd and adjust the tempo and energy of their selections in real time, escalating or reducing intensity based on audience response (Digital DJ Tips, 2023).

Energy and danceability are two audio features that directly reflect a track's capacity to engage a crowd physically. Energy measures the perceptual intensity of a track — incorporating loudness, timbre, and dynamic range — while danceability evaluates rhythmic regularity, beat strength, and tempo stability. Tracks with high energy and danceability scores are strong candidates for peak-hour DJ sets, while lower-energy tracks are often used during warm-up or cool-down phases. SpotOnTrack explains that these features, as measured by Spotify, are designed to capture the physical and emotional response a track is likely to produce in a listener (SpotOnTrack, 2023).

Musical key also plays an important role in song selection. DJs practicing harmonic mixing — a technique that ensures adjacent tracks share compatible keys — use systems like the Camelot Wheel to identify which keys blend without producing dissonance. Minor keys tend to be associated with darker, more intense sets (common in techno and minimal), while major keys often appear in more uplifting styles like progressive house and trance. The distribution of keys across a DJ's selections can reveal deliberate stylistic choices about mood and emotional arc.

The academic study of audio features in music has confirmed their utility for automated classification and recommendation. Craft et al. (2005) demonstrated that audio features extracted from songs in a user's playlist can be used to recommend new tracks with similar characteristics, validating the idea that quantifiable audio properties capture meaningful musical similarity. Similarly, Moffat et al. (2015) evaluated ten audio feature extraction toolboxes and found strong agreement across tools on features such as tempo, key, and spectral energy, confirming the reliability of these measurements as analytical inputs.

Together, BPM, energy, danceability, and key form a core set of features that define the character of a track in the context of a DJ performance. Analyzing these features across a large collection of DJ-relevant songs allows us to identify patterns in what types of music are selected for different genres and performance contexts.

**Sources:**
- Digital DJ Tips. (2023). *How DJs Always Know What Song to Play Next Without Panicking*. https://www.digitaldjtips.com/how-djs-always-know-what-song-to-play-next-without-ever-panicking/
- SpotOnTrack. (2023). *What do the Audio Features Mean?* https://help.spotontrack.com/article/what-do-the-audio-features-mean
- Craft, A., Wiggins, G., & Crawford, T. (2005). How many beans make five? The consensus problem in music-genre classification. *Machine Learning*, 65(2–3). https://doi.org/10.1007/s10994-005-5824-7
- Moffat, D., Ronan, D., & Reiss, J. D. (2015). *An Evaluation of Audio Feature Extraction Toolboxes*. Queen Mary University of London. https://qmro.qmul.ac.uk/xmlui/bitstream/handle/123456789/13075/Moffatt%20AN%20EVALUATION%20OF%20AUDIO%20FEATURE%202015%20Published.pdf?sequence=2

## Dataset Generality
The dataset used in this project consists of 14,328 tracks drawn from 17 DJ-relevant genres including techno, house, deep-house, progressive-house, trance, EDM, electronic, electro, dance, minimal-techno, detroit-techno, chicago-house, hardstyle, hardcore, industrial, ambient, and club. This breadth of genres ensures the dataset is not biased toward any single DJ style or event type, and reflects the actual diversity of music played across different DJ performance contexts — from underground raves to mainstream music festivals.

The dataset spans 6,528 unique artists, which prevents any single performer from dominating the distribution and ensures that the audio feature patterns observed reflect genre-level trends rather than one artist's stylistic preferences. BPM values range from 60 to 200 with a median of 124.98, energy ranges from 0.001 to 1.0 with a median of 0.779, and danceability ranges from 0.06 to 0.983 with a median of 0.647 — all indicating sufficient variation across the full meaningful range of each feature.

The original source dataset (maharshipandya, Kaggle, 2023) was constructed using the Spotify Web API, which is widely used in music information retrieval research as a reliable source of audio feature measurements. The scale of 14,328 records across 17 genres provides enough data to represent meaningful variation in the features being analyzed, supporting statistically sound conclusions about what audio characteristics define DJ-selected music.

## Data Transformations
### Transformation 1: Type Coercion
**Description:** All quantitative columns (bpm, energy, danceability, loudness, valence, instrumentalness) were coerced to numeric types using pandas `pd.to_numeric()` with `errors='coerce'`, converting any non-numeric values to NaN for downstream removal.

**Soundness Justification:** This transformation does not alter any valid numeric values — it only flags malformed entries (such as strings in numeric fields) as missing. No semantics are changed; valid data is preserved exactly as-is.

### Transformation 2: Dropping Missing Values
**Description:** Rows with missing values in any of the required columns (track_name, artist_name, bpm, energy, danceability, loudness, valence, instrumentalness) were removed from the dataset.

**Soundness Justification:** Records with missing values in key analytical fields cannot meaningfully contribute to summary statistics, correlations, or visualizations. Removing them avoids introducing bias from imputed or assumed values, and the number of dropped rows was minimal relative to the 14,328-record dataset.

### Transformation 3: Deduplication
**Description:** Duplicate rows sharing the same Spotify track ID were removed, keeping only the first occurrence of each unique track.

**Soundness Justification:** Duplicate entries for the same track would artificially inflate the frequency of that track's audio features in the analysis, skewing distributions and correlations. Removing duplicates ensures each song contributes exactly once to the dataset, preserving the integrity of statistical measures.

### Transformation 4: BPM Outlier Removal
**Description:** Tracks with a BPM value below 60 or above 200 were removed (69 tracks total). The realistic BPM range for DJ-played music spans approximately 60–200 BPM across all relevant genres.

**Soundness Justification:** BPM values outside this range are almost certainly Spotify tempo detection errors rather than legitimate musical tempos. No real DJ set track falls below 60 or above 200 BPM; removing these entries eliminates noise without discarding usable data or changing the semantic meaning of the remaining records.

## Visualizations
### Visual 1: BPM vs Energy (scatter_bpm_vs_energy.png)
**Analysis:** The scatter plot of BPM versus Energy reveals a moderate positive correlation (r = 0.26), indicating that higher-tempo tracks tend to have slightly higher energy levels. The relationship is most pronounced in the 130–160 BPM range, where energy values cluster densely above 0.7, which corresponds to the typical techno and hardstyle tempo range. This suggests that DJs selecting faster tracks are also likely selecting more intense, high-energy music, consistent with how these genres are used to build crowd intensity.

### Visual 2: BPM vs Danceability (scatter_bpm_vs_danceability.png)
**Analysis:** The scatter plot of BPM versus Danceability shows a weak negative correlation (r = -0.11), meaning that higher BPM tracks are marginally less danceable by Spotify's metric. This is somewhat counterintuitive but makes sense in context: extremely fast genres like hardcore and hardstyle (160–200 BPM) score lower on danceability because their rhythms are more aggressive than groove-oriented. The most danceable tracks are concentrated in the 115–130 BPM range, aligning with house and deep-house, which are designed specifically to maximize floor appeal.

### Visual 3: Energy vs Danceability (scatter_energy_vs_danceability.png)
**Analysis:** The scatter plot of Energy versus Danceability shows a weak positive correlation (r = 0.10), indicating these two features are largely independent of each other. This is musically meaningful: a track can be highly energetic but not particularly danceable (e.g., aggressive industrial techno), or highly danceable but moderate in energy (e.g., laid-back deep house). The spread across all quadrants confirms that DJs have access to a rich variety of tracks that differ in how they combine energy and danceability, allowing for nuanced set construction.

### Visual 4: Distribution of Musical Keys (histogram_key.png)
**Analysis:** The key distribution histogram shows that C# Major is the most common key (1,213 occurrences) across DJ-relevant tracks, followed by other sharp/flat keys, while D# Major is the least common (192 occurrences). The distribution is relatively uneven, with certain keys appearing far more frequently than others, which may reflect production conventions in electronic music rather than acoustic constraints. This has practical implications for harmonic mixing: DJs using key-based transition systems will encounter certain keys far more often than others in their libraries.

### Visual 5: Top 20 Artists by Track Count (histogram_artist.png)
**Analysis:** The artist frequency histogram shows that the dataset spans 6,528 unique artists, with no single artist overwhelming the distribution — the most frequent artist appears in only 139 tracks out of 14,328. The long tail of artist representation confirms that the dataset is not dominated by any one performer, which supports the generalizability of the audio feature patterns observed. The diversity of artists across genres ensures that the correlations and statistics computed reflect genre-level characteristics rather than individual artist styles.
