# cleans data/submissions_raw.csv and saves it as data/submissions_clean.csv

import pandas as pd

raw_data = pd.read_csv("data/submissions_raw.csv")
regions = pd.read_csv("data/country_regions.csv")

# producer column only has values for 1956
data = raw_data.drop(columns=["Producer(s)"])

# shorter column names
data = data.rename(columns={
    "Submitting country": "country",
    "Film title used in nomination": "film",
    "Original title": "original_title",
    "Language(s)": "languages",
    "Director(s)": "directors",
    "Result": "result",
})

# remove wikipedia footnote marks like [44] from the text columns
text_columns = ["country", "film", "original_title", "languages", "directors", "result"]
for column in text_columns:
    data[column] = data[column].str.replace(r"\[.*?\]", "", regex=True).str.strip()

# puts the 8 result values into 5 groups
result_groups = {
    "Won Academy Award": "won",
    "Nominated": "nominated",
    "Made shortlist": "shortlisted",
    "Not nominated": "not nominated",
    "Disqualified": "did not reach voters",
    "Withdrawn": "did not reach voters",
    "Not on the final list": "did not reach voters",
    # uruguay 1993, the academy revoked the nomination
    "Nominated and Disqualified": "did not reach voters",
}
data["result_group"] = data["result"].map(result_groups)

# add the UN region for each country
data = data.merge(regions, on="country", how="left")

# checks
print("rows:", len(data))
print("rows with no result group:", data["result_group"].isna().sum())
print("rows with no region:", data["region"].isna().sum())
print(data["result_group"].value_counts())

data = data[["ceremony", "award_year", "country", "region", "film", "original_title",
             "languages", "directors", "result", "result_group"]]
data.to_csv("data/submissions_clean.csv", index=False)
