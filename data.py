import json
from pathlib import Path

import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent
CSV_PATH = REPO_ROOT / "data" / "crunchbase_odm_orgs.csv"
JSON_PATH = REPO_ROOT / "data" / "usa_ac_companies.json"


# Question 1
def load_companies(csv_path=CSV_PATH):
    df = pd.read_csv(csv_path)
    return df.dropna(subset=["name"])


# Question 2
def filter_usa_ac(df):
    return df[(df["country_code"] == "USA") & (df["name"].str.startswith("Ac"))]


# Question 3
def dataframe_to_records(df):
    return json.loads(df.to_json(orient="records"))


def save_records(records, json_path=JSON_PATH):
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)


def load_records(json_path=JSON_PATH):
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)


# Question 4
def filter_new_york(df):
    return df[df["city"] == "New York"]


# Question 5
def filter_by_city(df, city):
    target = str(city).strip().lower()
    return df[df["city"].str.strip().str.lower() == target]


def main():
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 200)

    # Question 1
    df = load_companies()
    print("=== Question 1 ===")
    print("Count of rows:", len(df))
    print(df.head())

    # Question 2
    df_usa_ac = filter_usa_ac(df)
    print("\n=== Question 2 ===")
    print("Count of rows:", len(df_usa_ac))
    print(df_usa_ac.head())

    # Question 3
    records = dataframe_to_records(df_usa_ac)
    print("\n=== Question 3 ===")
    print("Count of JSON objects:", len(records))
    for record in records[:5]:
        print(json.dumps(record, indent=2))
    save_records(records)
    loaded = load_records()
    print("Wrote:", JSON_PATH.relative_to(REPO_ROOT))
    print("Records in the resulting file:", len(loaded))

    # Question 4
    df_from_file = pd.DataFrame(load_records())
    df_ny = filter_new_york(df_from_file)
    print("\n=== Question 4 ===")
    print("Count of rows:", len(df_ny))
    print(df_ny.to_string())


if __name__ == "__main__":
    main()
