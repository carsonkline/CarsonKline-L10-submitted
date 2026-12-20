import pandas as pd
from flask import Flask, jsonify, request

import data

app = Flask(__name__)

companies = data.load_companies()


def new_york_companies():
    if not data.JSON_PATH.exists():
        data.save_records(data.dataframe_to_records(data.filter_usa_ac(companies)))
    df_from_file = pd.DataFrame(data.load_records())
    return data.filter_new_york(df_from_file)


def companies_in_city(city):
    return data.dataframe_to_records(data.filter_by_city(companies, city))


@app.route("/")
def home():
    return """<h1>Crunchbase companies</h1>
    <ul>
      <li><a href="/ny">Question 4: New York companies from the USA "Ac" file</a></li>
      <li><a href="/city">Question 5: search the original dataset by city</a></li>
    </ul>"""


# Question 4
@app.route("/ny")
def new_york_page():
    df_ny = new_york_companies()
    table = df_ny.to_html(index=False, border=1)
    return f"<h1>New York companies ({len(df_ny)})</h1>{table}"


# Question 5: GET shows a form, POST returns a JSON list of companies in the submitted city
@app.route("/city", methods=["GET", "POST"])
def city_form():
    if request.method == "GET":
        return """<form method="POST">
                    <label for="city">Enter a city name:</label>
                    <input type="text" name="city" id="city" placeholder="Enter a city name">
                    <button type="submit">Submit</button>
                  </form>"""
    try:
        city = request.form["city"].strip()
    except KeyError:
        return "Please enter a city name in the form.", 400
    if city == "":
        return "Please enter a city name in the form.", 400
    return jsonify(companies_in_city(city))


@app.route("/api/companies/<city>")
def companies_by_city(city):
    return jsonify(companies_in_city(city))


if __name__ == "__main__":
    app.run(host="localhost", port=5005)
