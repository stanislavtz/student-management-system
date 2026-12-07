import sqlite3
from PyQt6.QtWidgets import QMainWindow, QTableWidget, QTableWidgetItem, QToolBar
from PyQt6.QtGui import QAction, QIcon

from models.InsertDialog import InsertDialog
from models.SearchDialog import SearchDialog


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Set main window title and size
        self.setWindowTitle("Student Manager System")
        self.resize(800, 600)

        # Add menu bar items and their actions
        file_menu_item = self.menuBar().addMenu("File")
        help_menu_item = self.menuBar().addMenu("Help")
        edit_menu_item = self.menuBar().addMenu("Edit")

        add_student_action = QAction("Add Student", self)
        file_menu_item.addAction(add_student_action)
        add_student_action.triggered.connect(self.insert_student)

        about_action = QAction("About", self)
        help_menu_item.addAction(about_action)

        search_student_action = QAction("Search Student", self)
        edit_menu_item.addAction(search_student_action)
        search_student_action.triggered.connect(self.search_student)

        # Create table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("id", "Name", "Course", "Mobile"))
        self.table.verticalHeader().setVisible(False) # Remove row indexes
        self.setCentralWidget(self.table)

        # Add toolbar with add student and search actions
        toolbar = QToolBar()
        toolbar.setMovable(True)
        self.addToolBar(toolbar)

        add_icon = QIcon("icons/add.png")
        add_action = QAction(add_icon, "",  self)
        toolbar.addAction(add_action)
        add_action.triggered.connect(self.insert_student)

        search_icon = QIcon("icons/search.png")
        search_action = QAction(search_icon, "", self)
        toolbar.addAction(search_action)
        search_action.triggered.connect(self.search_student)

    def load_data(self):
        """Load data from database and render it in table"""
        connection = sqlite3.connect("database.db")
        data = connection.execute("SELECT * FROM students ORDER BY id")
        students = data.fetchall()

        self.table.setRowCount(len(students))
        for row_index, student in enumerate(students):
            for col_index, value in enumerate(student):
                self.table.setItem(row_index, col_index, QTableWidgetItem(str(value)))

        connection.close()

    def insert_student(self):
        """Open modal window to insert student into table"""
        insert_dialog = InsertDialog()
        insert_dialog.exec()
        self.load_data() # Refresh window

    def search_student(self):
        """Open modal window to search for student from table"""
        search_dialog = SearchDialog(self)
        search_dialog.exec()
        self.load_data() # Refresh window

