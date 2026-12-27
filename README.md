# COVID-19 Data App

## About
The web app shows COVID-19 numbers for every country cases ,deaths and population .
We got the numbers from disease.sh . 
The data page is for search ,and the dashboard is for charts, and manage is for delete and add and edit .

## Install
You need Python 3.11 or newer.

```bash
git clone https://github.com/naser905/CST1510_CW2.git
cd CST1510_CW2
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
On Windows use .venv\Scripts\activate instead of the "source" line .
## Run

```bash
python load_data.py
streamlit run main.py
```
The first command fills the database , the second opens the web app after that you make an account and login .
## Files

- main.py: register, login and log out 
- fetch_data.py: gets the numbers from the API 
- load_data.py: loads the data into the database
- app_model: the code for the users and the database
- pages: the three pages 
- test_app.py: the tests
## Tests

```bash
python -m pytest
```
all 10 tests ,pass .