import csv


class CSVReader:

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("Creating CSVReader Object")
            cls._instance = super().__new__(cls)

        return cls._instance

    def read_file(self, file_path):

        print(f"Reading file: {file_path}")

        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            return list(reader)

