import sqlite3

from ..domain.user import User


class SQLiteRepository:
    def __init__(self, database_path: str = "users.db") -> None:
        self._connection = sqlite3.connect(database_path)
        self._create_table()

    def _create_table(self) -> None:
        cursor = self._connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT NOT NULL,
                username TEXT NOT NULL,
                latitude REAL NOT NULL,
                longitude REAL NOT NULL,
                country TEXT,
                favorite_category TEXT
            )
        """)

        self._connection.commit()

    def save_batch(self, users: list[User]) -> None:
        cursor = self._connection.cursor()

        with self._connection:
            cursor.executemany(
                """
                INSERT INTO users (
                    user_id,
                    first_name,
                    last_name,
                    email,
                    username,
                    latitude,
                    longitude,
                    country,
                    favorite_category
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        user.id,
                        user.first_name,
                        user.last_name,
                        user.email,
                        user.username,
                        user.latitude,
                        user.longitude,
                        user.country,
                        user.favorite_category,
                    )
                    for user in users
                ],
            )

    def count_users(self) -> int:
        cursor = self._connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM users")

        row = cursor.fetchone()

        return row[0] if row is not None else 0

    def close(self) -> None:
        self._connection.close()