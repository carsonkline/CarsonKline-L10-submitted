# CarsonKline-L10-submitted

## Lesson 10 Assignment

Solutions for the Lesson 10 assignment (Crunchbase organizations: pandas, JSON, Flask, and Git).

- `data.py`: Questions 1-4 as reusable functions, plus the city lookup used in Question 5. Running it prints every Question 1-4 result.
- `app.py`: the Flask app.
  - `/`: home page with links.
  - `/ny`: Question 4 webpage, an HTML table of the New York companies from `data/usa_ac_companies.json`.
  - `/city`: Question 5 form. GET shows the form; POST returns a JSON list of companies in that city from the original dataset.
  - `/api/companies/<city>`: the same Question 5 lookup, with the city in the URL.`

## Setup

1. Put `crunchbase_odm_orgs.csv` in the `data/` folder. Files in `data/` are ignored by git, so the CSV is not in the repo.
2. Required Python packages: `pandas`, `flask` (install with `pip install pandas flask`).

## Run

From the repo root:
```
python data.py
python app.py
```
`python data.py` prints the Question 1-4 results and writes `data/usa_ac_companies.json`.
Then open http://localhost:5005/ and follow the links. 

To see the notebook with its outputs, open `notebooks/Lesson10_Assignment.ipynb` in Jupyter or VS Code. To re-run it, use Run All.
