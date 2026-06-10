# a Douban movie data crawler

## Environment: Python 3.x, requests, BeautifulSoup

## Installation:
```bash
pip install -r requirements.txt
```

## Usage:
```bash
python scraper.py
```

## Output:
The output will be a CSV file named `douban_top250.csv` containing the following columns:
- Name: The name of the movie
- Rating: The rating (0-10) of the movie
- Number of Votes: The number of votes the movie has received
- Quote: A short quote or tagline associated with the movie (if available)
