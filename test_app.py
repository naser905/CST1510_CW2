import sqlite3

import pandas as pd

from app_model.country import Country
from app_model.schema import create_user_table
from app_model.users import generate_hash, login_user, register_user
from fetch_data import tidy_data


def test_death_rate():
    country = Country("Test", 100, 5, 1000)
    assert country.death_rate() == 5


def test_death_rate_zero_cases():
    country = Country("Test", 0, 0, 1000)
    assert country.death_rate() == 0


def test_case_rate():
    country = Country("Test", 100, 5, 1000)
    assert country.case_rate() == 10


def test_case_rate_zero_population():
    country = Country("Test", 100, 5, 0)
    assert country.case_rate() == 0


def make_database():
    """An empty database in memory, so the real app.db is never touched."""
    conn = sqlite3.connect(":memory:")
    create_user_table(conn)
    return conn


def test_password_is_hashed():
    assert generate_hash("password123") != "password123"


def test_login_correct_password():
    conn = make_database()
    register_user(conn, "nasr", "password123")
    ok, message = login_user(conn, "nasr", "password123")
    assert ok == True


def test_login_wrong_password():
    conn = make_database()
    register_user(conn, "nasr", "password123")
    ok, message = login_user(conn, "nasr", "wrong")
    assert ok == False


def test_register_short_password():
    conn = make_database()
    ok, message = register_user(conn, "nasr", "123")
    assert ok == False


def test_register_long_password():
    conn = make_database()
    ok, message = register_user(conn, "nasr", "a" * 80)
    assert ok == False


def test_blank_continent_is_removed():
    df = pd.DataFrame({
        "country": ["Syria", "Ship"],
        "continent": ["Asia", ""],
        "cases": [10, 5],
        "deaths": [1, 0],
        "population": [100, 0],
    })
    assert len(tidy_data(df)) == 1