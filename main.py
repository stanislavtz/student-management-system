import sys
import sqlite3
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QTableWidget, QGridLayout, \
    QTableWidgetItem, QDialog, QVBoxLayout, QLineEdit, QComboBox, QPushButton


class InsertDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Insert Student")
        self.resize(300, 200)

        layout = QVBoxLayout()
        self.name_field = QLineEdit()
        self.name_field.setPlaceholderText("Name")
        layout.addWidget(self.name_field)

        self.course_field = QComboBox()
        self.course_field.setPlaceholderText("Course")
        self.course_field.addItems(["Mathematics", "Physics", "Chemistry", "History"])
        layout.addWidget(self.course_field)

        self.phone_num_field = QLineEdit()
        self.phone_num_field.setPlaceholderText("Phone Number")
        layout.addWidget(self.phone_num_field)

        self.submit_button = QPushButton("Add Student")
        self.submit_button.clicked.connect(self.save_record)
        layout.addWidget(self.submit_button)

        self.setLayout(layout)

    def save_record(self):
        connection = sqlite3.connect("database.db")
        cursor = connection.cursor()

        name = self.name_field.text()
        course = self.course_field.currentText()
        mobile = self.phone_num_field.text()

        query = f"""INSERT INTO students (name, course, mobile) VALUES (?, ?, ?)"""
        values = (name, course, mobile)

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        self.accept()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Manager System")
        self.resize(800, 600)

        file_menu_item = self.menuBar().addMenu("File")
        help_menu_item = self.menuBar().addMenu("Help")

        add_student_action = QAction("Add Student", self)
        file_menu_item.addAction(add_student_action)
        add_student_action.triggered.connect(self.insert_student)

        about_action_item = QAction("About", self)
        help_menu_item.addAction(about_action_item)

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




app = QApplication(sys.argv)
window = MainWindow()
window.show()
window.load_data()
sys.exit(app.exec())
