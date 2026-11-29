# Who Gets Seen?

CS448B final project, Autumn 2026, by Janhavi Purkar.

It's an interactive article about the Oscar for Best International Feature Film (it was called Best Foreign Language Film until 2019). I looked at every film that countries have submitted since 1956 and which ones actually got nominated.

You can see it here: https://janhavipurkar.github.io/oscars-project/

## Files

- `index.html`: the article and the three charts, made with D3
- `get_submissions.py`: gets the submissions tables from Wikipedia and saves them in `data/submissions_raw.csv`
- `clean_submissions.py`: cleans the data, adds the result groups and regions, and saves `data/submissions_clean.csv`
- `data/country_regions.csv`: the UN region for each country

## Running it

To get the data again:

```
python3 -m venv venv
source venv/bin/activate
python3 -m pip install pandas lxml requests
python3 get_submissions.py
python3 clean_submissions.py
```

To see the article, run `python3 -m http.server` and go to http://localhost:8000

## Data

The submissions are from Wikipedia's yearly lists of submissions for the category (1956 to 2025). I checked all the winners and nominees against the Academy's ceremony pages on oscars.org, and the regions are from the UN's M49 list.
