# COVID-19 Data App

A Streamlit web app for exploring COVID-19 cases, deaths and population by country.
Users register, log in, search the data, see charts, and add, edit or delete rows.

## Data

The data comes from the free disease.sh API: https://disease.sh/v3/covid-19/countries

A copy is saved in `DATA/raw.csv`, so the app can be set up without calling the API.

## Install

Python 3.11 or newer is needed.

```bash
git clone https://github.com/naser905/CST1510_CW2.git
cd CST1510_CW2
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, use `.venv\Scripts\activate` instead of the `source` line.

## Run

```bash
python load_data.py
streamlit run main.py
```

Then register an account on the home page and log in.

Running `load_data.py` again resets the country data. User accounts are kept.

To download fresh data first, run `python fetch_data.py`.

## Pages

| Page | What it does |
|---|---|
| Home | Register, log in and log out |
| Data | Search and sort the table |
| Dashboard | Charts, filters, and the death rate and case rate of one country |
| Manage | Add, edit and delete rows |

## Project structure

```
CST1510_CW2/
├── main.py              home page: register and log in
├── fetch_data.py        gets the data from the API and cleans it
├── load_data.py         fills the database from raw.csv
├── test_app.py          10 automated tests
├── requirements.txt     packages to install
├── app_model/
│   ├── db.py            connects to the database
│   ├── schema.py        creates the users table
│   ├── users.py         password hashing, register and login
│   ├── records.py       create, read, update and delete rows
│   ├── session.py       remembers who is logged in
│   └── country.py       the Country class
├── pages/
│   ├── 1_Data.py
│   ├── 2_Dashboard.py
│   └── 3_Manage.py
└── DATA/
    └── raw.csv          the data set
```

## Tests

```bash
python -m pytest
```

The 10 tests cover the Country class, password hashing, login, registration rules and data cleaning.

## Security

- Passwords are stored as bcrypt hashes, never as plain text.
- SQL values are passed with `?` placeholders.
- The database file is listed in `.gitignore`, so accounts are not uploaded.
