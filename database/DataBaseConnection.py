import sqlite3


class DataBaseConnection:
    def __init__(self, database_file="database/database.db"):
        self.database_file = database_file

    def connect(self):
        connection = sqlite3.connect(self.database_file)
        return connection
