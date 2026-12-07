import sqlite3
from PyQt6.QtWidgets import QDialog, QHBoxLayout, QLineEdit, QPushButton


class SearchDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Search")
        self.resize(300, 50)

        layout = QHBoxLayout()

        self.search_field = QLineEdit()
        self.search_field.setPlaceholderText("Search for student")
        layout.addWidget(self.search_field)

        self.search_button = QPushButton("Search")
        self.search_button.clicked.connect(self.search)
        layout.addWidget(self.search_button)

        self.setLayout(layout)

    def search(self):
        conn = sqlite3.connect("database.db")
        name = self.search_field.text()

        query = "SELECT * FROM students WHERE name LIKE ?"
        data = conn.execute(query, (f"%{name}%",))
        searched_students = data.fetchall()

        print(searched_students)
        conn.close()

        self.accept()
