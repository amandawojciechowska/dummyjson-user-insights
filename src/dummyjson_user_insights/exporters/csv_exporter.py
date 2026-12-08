import csv
from pathlib import Path

from ..domain.user import User


class CsvExporter:
    def __init__(self, file_path: str = "users.csv"):
        self.file_path = Path(file_path)

    def export(self, users: list[User]) -> None:
        with open(self.file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(
                [
                    "first_name",
                    "last_name",
                    "email",
                    "username",
                    "latitude",
                    "longitude",
                    "country",
                    "favorite_category",
                ]
            )

            for user in users:
                writer.writerow(
                    [
                        user.first_name,
                        user.last_name,
                        user.email,
                        user.username,
                        user.latitude,
                        user.longitude,
                        user.country,
                        user.favorite_category,
                    ]
                )