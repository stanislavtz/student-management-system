import sqlite3
from PyQt6.QtWidgets import QMainWindow, QTableWidget, QTableWidgetItem
from PyQt6.QtGui import QAction

from models.InsertDialog import InsertDialog
from models.SearchDialog import SearchDialog


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Manager System")
        self.resize(800, 600)

        file_menu_item = self.menuBar().addMenu("File")
        help_menu_item = self.menuBar().addMenu("Help")
        edit_menu_item = self.menuBar().addMenu("Edit")

        add_student_action = QAction("Add Student", self)
        file_menu_item.addAction(add_student_action)
        add_student_action.triggered.connect(self.insert_student)

        about_action_item = QAction("About", self)
        help_menu_item.addAction(about_action_item)

        search_student_action = QAction("Search Student", self)
        edit_menu_item.addAction(search_student_action)
        search_student_action.triggered.connect(self.search_student)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("id", "Name", "Course", "Mobile"))
        self.table.verticalHeader().setVisible(False)
        self.setCentralWidget(self.table)

    def load_data(self):
        connection = sqlite3.connect("database.db")
        data = connection.execute("SELECT * FROM students ORDER BY id")
        students = data.fetchall()

        self.table.setRowCount(len(students))
        for row_index, student in enumerate(students):
            for col_index, value in enumerate(student):
                self.table.setItem(row_index, col_index, QTableWidgetItem(str(value)))

        connection.close()

    def insert_student(self):
        insert_dialog = InsertDialog()
        insert_dialog.exec()
        self.load_data()

    def search_student(self):
        search_dialog = SearchDialog(self)
        search_dialog.exec()
        self.load_data()

