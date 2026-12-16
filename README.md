# Movie Recommender

A content-based movie recommendation system built with Python. The application analyzes movie metadata to identify and recommend films with similar characteristics, then displays the results in a desktop interface.

## Overview

The recommendation engine uses TF-IDF vectorization and cosine similarity to compare movies based on their plot descriptions, genres, keywords, cast, and directors.

Users can enter a movie title and receive five ranked recommendations. The application also retrieves the highest-ranked recommendation's poster through the TMDB API.

## Application Preview

![Movie Recommender Screenshot](screenshots/movie-recommender.png)

## Technologies

| Technology | Application |
|---|---|
| Python | Application development |
| Pandas | Data manipulation and preprocessing |
| Scikit-learn | TF-IDF vectorization and cosine similarity |
| NLTK | Text preprocessing and stemming |
| Tkinter | Desktop user interface |
| TMDB API | Movie poster retrieval |
| Requests | API communication |
| Pillow | Image processing |
| python-dotenv | Environment variable management |

## Recommendation Methodology

The recommendation engine follows a content-based filtering approach.

**1. Data Preparation**

The TMDB 5000 Movies and Credits datasets are merged and cleaned using Pandas. Missing values and duplicate records are removed.

**2. Feature Engineering**

Movie overviews, genres, keywords, the top three cast members, and directors are extracted and combined into a single text feature.

**3. Text Processing**

NLTK's PorterStemmer is applied to normalize words and reduce variations in text.

**4. TF-IDF Vectorization**

Scikit-learn's `TfidfVectorizer` converts the processed movie descriptions into numerical representations. The model uses a maximum of 5,000 features and English stop-word removal.

**5. Similarity Calculation**

Cosine similarity is calculated between movie vectors. The system ranks movies by their similarity to the selected title and returns the top five results.

**6. Poster Retrieval**

The TMDB API is used to retrieve poster paths using movie IDs. Poster images are downloaded and displayed in the desktop interface using Pillow.

## Project Structure

```text
Movie-Recommender/
│
├── screenshots/
│   └── movie-recommender.png
│
├── main.py
├── ui.py
├── requirements.txt
├── .gitignore
├── tmdb_5000_movies.csv
└── tmdb_5000_credits.csv
```

## Installation

**Requirements**
- Python 3.10+
- TMDB API Read Access Token

**1. Clone the repository**

```bash
git clone https://github.com/ricardourbinaa/Movie-Recommender.git
cd YOUR-REPOSITORY
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure TMDB API access**

Create a `.env` file in the project root:

```env
TMDB_API_TOKEN=your_read_access_token
```

Replace the placeholder with your own TMDB API Read Access Token.

**4. Add the datasets**

Place `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv` in the project root directory.

**5. Run the application**

```bash
python ui.py
```

Enter a movie title to generate recommendations.

Developed as a personal Python and machine learning project.
