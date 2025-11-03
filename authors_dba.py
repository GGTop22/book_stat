from db_connect import get_connection


def add_author(name, year_of_birth=None, year_of_death=None):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO authors (фио, \"year of birth\", \"year of death\") VALUES (%s, %s, %s) returning id",
            (name, year_of_birth, year_of_death)
        )
        x = cur.fetchone()
        print(x)
        conn.commit()


def get_all_authors():
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id,фио, \"year of birth\", \"year of death\" FROM authors ORDER BY id")
        return cur.fetchall()


def update_author(author_id, name, year_of_birth, year_of_death):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("UPDATE public.authors SET фио= %s, \"year of birth\"=%s, \"year of death\"=%s WHERE id=%s;",
                    (name, year_of_birth, year_of_death, author_id)
                    )
        return


def get_author_by_id(author_id):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id,фио, \"year of birth\", \"year of death\" FROM authors WHERE id=%s;",
                    (author_id,))
        return cur.fetchone()
