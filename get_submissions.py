# gets the submissions table from wikipedia for every ceremony (29th to 98th)
# saves it all into data/submissions_raw.csv

import time
from io import StringIO

import requests
import pandas as pd

# first and last ceremony to get
first_ceremony = 29
last_ceremony = 98

# wikipedia wants scripts to send a user agent
headers = {"User-Agent": "cs448b final project data collection"}


# turns a number into 29th, 61st, 62nd, 63rd etc
def get_ordinal(n):
    if n % 100 in [11, 12, 13]:
        return str(n) + "th"
    if n % 10 == 1:
        return str(n) + "st"
    if n % 10 == 2:
        return str(n) + "nd"
    if n % 10 == 3:
        return str(n) + "rd"
    return str(n) + "th"


# builds the wikipedia link for a ceremony
def get_page_url(ceremony):
    # category name is different from the 92nd ceremony on
    if ceremony >= 92:
        category = "Best_International_Feature_Film"
    else:
        category = "Best_Foreign_Language_Film"
    return ("https://en.wikipedia.org/wiki/List_of_submissions_to_the_"
            + get_ordinal(ceremony) + "_Academy_Awards_for_" + category)


all_tables = []

for ceremony in range(first_ceremony, last_ceremony + 1):
    url = get_page_url(ceremony)
    response = requests.get(url, headers=headers)

    # skip the page if it didn't load
    if response.status_code != 200:
        print(ceremony, "could not load page, status", response.status_code)
        continue

    tables = pd.read_html(StringIO(response.text))

    # find the table that has a result column
    submissions = None
    for table in tables:
        for column in table.columns:
            if "Result" in str(column):
                submissions = table
                break
        if submissions is not None:
            break

    if submissions is None:
        print(ceremony, "no table with a Result column")
        continue

    submissions["ceremony"] = ceremony
    # award year = ceremony + 1927 (29th = 1956, 98th = 2025)
    submissions["award_year"] = ceremony + 1927
    all_tables.append(submissions)

    print(ceremony, "-", len(submissions), "rows -", list(submissions.columns))

    # 1 second pause between pages
    time.sleep(1)

# combine all the years and save to csv
raw_data = pd.concat(all_tables)
raw_data.to_csv("data/submissions_raw.csv", index=False)
print("total rows:", len(raw_data))
