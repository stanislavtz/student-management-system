from PyQt6.QtWidgets import QMainWindow, QTableWidget, QTableWidgetItem, QToolBar, QStatusBar, \
    QPushButton
from PyQt6.QtGui import QAction, QIcon

from database.DataBaseConnection import DataBaseConnection

from models.InsertDialog import InsertDialog
from models.SearchDialog import SearchDialog
from models.EditDialog import EditDialog
from models.DeleteDialog import DeleteDialog
from models.AboutDialog import AboutDialog


def select_student(table):
    # Get current selected row data
    selected_row = table.currentRow()

    row_data = []

    for col in range(table.columnCount()):
        item = table.item(selected_row, col)

        if item:
            row_data.append(item.text())
        else:
            row_data.append(None)

    name, course, mobile = row_data

    # Fetch the student from database
    connection = DataBaseConnection().connect()
    with connection.cursor() as cursor:
        query = """
        SELECT * FROM students 
        WHERE name = %s AND course = %s AND mobile = %s
        """
        values = (name, course, mobile)
        cursor.execute(query, values)
        student = cursor.fetchone()

    return student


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
        about_action.triggered.connect(self.about)
        help_menu_item.addAction(about_action)

        search_student_action = QAction("Search Student", self)
        edit_menu_item.addAction(search_student_action)
        search_student_action.triggered.connect(self.search_student)

        # Create table
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(("Name", "Course", "Mobile"))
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

        # Add status bar with two buttons for edit and delete student
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

        # Detect a cell clicked
        self.table.cellClicked.connect(self.cell_clicked)

    def cell_clicked(self):
        """Detect any cell in the students table is been clicked"""
        edit_button = QPushButton("Edit Student", self)
        edit_button.clicked.connect(self.edit_student)

        delete_button = QPushButton("Delete Student", self)
        delete_button.clicked.connect(self.delete_student)

        # Removes buttons from status bar
        children = self.findChildren(QPushButton)
        for child in children:
            self.status_bar.removeWidget(child)

        # Add buttons to the status bar
        self.status_bar.addWidget(edit_button)
        self.status_bar.addWidget(delete_button)

    def load_data(self):
        """Load data from database and render it in table"""
        connection = DataBaseConnection().connect()
        with connection.cursor() as cursor:
            cursor.execute("SELECT name, course, mobile FROM students ORDER BY id")
            students = cursor.fetchall()

        self.table.setRowCount(len(students))
        for row_index, student in enumerate(students):
            for col_index, value in enumerate(student):
                self.table.setItem(row_index, col_index, QTableWidgetItem(str(value)))

        connection.close()

    def search_student(self):
        """Open modal window to search for student from table"""
        search_dialog = SearchDialog(self)
        search_dialog.exec()
        self.load_data() # Refresh window

    def insert_student(self):
        """Open modal window to insert student into table"""
        insert_dialog = InsertDialog()
        insert_dialog.exec()
        self.load_data() # Refresh window

    def edit_student(self):
        """Activate edit dialog"""
        # Select student from table
        student = select_student(self.table)

        # Render Edit dialog on the screen
        student_id, name, course, mobile = student
        edit_dialog = EditDialog(student_id, name, course, mobile)
        edit_dialog.exec()
        self.load_data() # Refresh main window table

    def delete_student(self):
        """Activate delete dialog"""
        # Select student from table
        student = select_student(self.table)

        # Render delete dialog
        student_id = student[0]
        delete_dialog = DeleteDialog(self, student_id)
        delete_dialog.exec()

    @staticmethod
    def about():
        about_dialog = AboutDialog()
        about_dialog.exec()
