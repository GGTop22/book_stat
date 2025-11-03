import psycopg2
from datetime import datetime
from db_connect import get_connection


def init_db():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id SERIAL PRIMARY KEY,
                isbn BIGINT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                year INT
            )
        """)
        conn.commit()


def add_book(isbn, title, author, year):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO books (isbn, title, author, year) VALUES (%s, %s, %s, %s)",
            (isbn, title, author, year)
        )
        conn.commit()


def get_all_books():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT isbn, title, author, year FROM books ORDER BY isbn")
        return cur.fetchall()


def get_all_years():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT year FROM books")
        stroki = cur.fetchall()
        nums=[tup[0] for tup in stroki]
        return nums

def get_stats_by_author():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT author, COUNT(*) FROM books GROUP BY author ORDER BY COUNT(*) DESC")
        return cur.fetchall()


def get_stats_by_year():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT year, COUNT(*) FROM books GROUP BY year ORDER BY year")
        return cur.fetchall()
