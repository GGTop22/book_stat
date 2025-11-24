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


def add_book(isbn, title, author_list, year,genre_list=[]):
    with get_connection() as conn:
        cur = conn.cursor()
        #Нужно научиться работать со списком авторов
        cur.execute(
            f"""-- 1. Добавляем книгу
INSERT INTO books (isbn, title, "year")
VALUES ({isbn}, '{title}', {year});""")
        # conn.commit()
        for author in author_list:
            cur.execute(
            f"""-- 2. Добавляем автора, если его нет
            INSERT INTO authors (фио)
            SELECT '{author}'
            WHERE NOT EXISTS (
                SELECT 1 FROM authors WHERE фио = '{author}'
            );
            
            -- 3. Добавляем связь книга–автор
            INSERT INTO author_of_book (book_isbn, author_id)
            SELECT {isbn}, id
            FROM authors
            WHERE фио = '{author}'
            ON CONFLICT DO NOTHING;
            """)

        for genre in genre_list:
            cur.execute(
             f"""
                -- 3. Добавляем связь книга–жанр
                INSERT INTO genre (genre_name, isbn_of_book) values('{genre}', {isbn})
                ON CONFLICT DO NOTHING;
                """)

        conn.commit()

def get_all_books():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            f"""
            SELECT isbn, title, coalesce ( STRING_AGG(фио,', '), ''), year , 
            coalesce ( STRING_AGG(genre.genre_name ,', '), '') 
            from books left join author_of_book on book_isbn = isbn left join authors on author_id  = id left join genre on genre.isbn_of_book = books.isbn 
            group by isbn, title,year 
            """)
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
        cur.execute("SELECT фио, COUNT(*) FROM authors JOIN author_of_book on id = author_id GROUP BY фио ORDER BY COUNT(*) DESC")
        return cur.fetchall()


def get_stats_by_year():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT year, COUNT(*) FROM books GROUP BY year ORDER BY year")
        return cur.fetchall()


def update_book(isbn, title, author_list, year, genre_list):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            UPDATE public.books
            SET title = '%s',
                year = %s,
            WHERE isbn = %s;
            """,
            (isbn,title, year)
        )
        # Нужно запомнить к каким жанрам относится книга
        for genre in genre_list:
            cur.execute(
                f"""
            -- 3. Добавляем связь книга–автор
            INSERT INTO genre (genre_name, isbn_of_book) values ('{genre}', {isbn})) 
            ON CONFLICT DO NOTHING;
            """)
        cur.connection.commit()
        return
