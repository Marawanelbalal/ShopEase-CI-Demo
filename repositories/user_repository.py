
from pathlib import Path

from core.csv_reader import CSVReader
from models.user import User


DATA_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "users.csv"
)


class UserRepository:

    def __init__(self):
        self.file = CSVReader()

    def get_all(self):

        rows = self.file.read_file(DATA_FILE)

        users = []

        for row in rows:
            user = User(
                row["id"],
                row["name"],
                row["email"]
            )

            users.append(user)

        return users

    def get_by_id(self, id):

        users = self.get_all()

        for user in users:
            if user.id == id:
                return user

        return None
