import sqlite3
import re

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QDialog, QHBoxLayout, QLineEdit, QPushButton

class SearchDialog(QDialog):
    def __init__(self, window):
        super().__init__()
        self.window = window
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
        self.clear_selection()

        connection = sqlite3.connect("database.db")
        name = self.search_field.text()

        if name:
            query = "SELECT * FROM students WHERE name LIKE ?"
            data = connection.execute(query, (f"%{name}%",))
            searched_students = data.fetchall()
            for student in searched_students:
                student_name = student[1]
                items = self.window.table.findItems(
                    student_name,
                    Qt.MatchFlag.MatchFixedString
                )

                for item in items:
                    print(item.text())
                    item.setSelected(True)
        else:
            self.clear_selection()

        connection.close()

        self.accept()

    def clear_selection(self):
        items = self.window.table.findItems(
            "*",
            Qt.MatchFlag.MatchWildcard
        )

        for item in items:
            item.setSelected(False)