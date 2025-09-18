import psycopg2, psycopg2.extras
from flask import current_app

def get_conn():
    return psycopg2.connect(
        conn = psycopg2.connect(
        host=current_app.config.get("DB_SERVER"),
        database=current_app.config.get("DB_DATABASE"),
        user=current_app.config.get("DB_USER"),
        password=current_app.config.get("DB_PASSWORD"))
    )