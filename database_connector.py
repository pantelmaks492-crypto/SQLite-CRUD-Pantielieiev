from contextlib import closing
from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).with_name("data.db")
CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    genre TEXT NOT NULL,
    year INTEGER NOT NULL CHECK (year BETWEEN 1 AND 9999),
    status TEXT NOT NULL CHECK (status IN ('Заплановано', 'Читаю', 'Прочитано'))
);
"""


def create_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_db_table():
    with closing(create_connection()) as connection, connection:
        connection.execute(CREATE_TABLE_SQL)


def insert_item(data):
    with closing(create_connection()) as connection, connection:
        connection.execute(
            """INSERT INTO books (title, author, genre, year, status)
               VALUES (:title, :author, :genre, :year, :status)""",
            data,
        )


def get_all_items():
    with closing(create_connection()) as connection:
        return connection.execute("SELECT * FROM books ORDER BY id DESC").fetchall()


def get_item_by_id(item_id):
    with closing(create_connection()) as connection:
        return connection.execute(
            "SELECT * FROM books WHERE id = ?", (item_id,)
        ).fetchone()


def update_item(item_id, new_data):
    with closing(create_connection()) as connection, connection:
        cursor = connection.execute(
            """UPDATE books
               SET title = :title, author = :author, genre = :genre,
                   year = :year, status = :status
               WHERE id = :id""",
            dict(new_data, id=item_id),
        )
        return cursor.rowcount == 1


def delete_item(item_id):
    with closing(create_connection()) as connection, connection:
        cursor = connection.execute("DELETE FROM books WHERE id = ?", (item_id,))
        return cursor.rowcount == 1
