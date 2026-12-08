from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QPushButton, QComboBox
from database.DataBaseConnection import DataBaseConnection


class InsertDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Add New Student")
        self.resize(300, 200)

        layout = QVBoxLayout()
        self.name_field = QLineEdit()
        self.name_field.setPlaceholderText("Name")
        layout.addWidget(self.name_field)

        self.course_field = QComboBox()
        self.course_field.setPlaceholderText("Course")
        courses = ["Mathematics", "Physics", "Chemistry", "History"]
        self.course_field.addItems(courses)
        layout.addWidget(self.course_field)

        self.phone_num_field = QLineEdit()
        self.phone_num_field.setPlaceholderText("Phone Number")
        layout.addWidget(self.phone_num_field)

        self.submit_button = QPushButton("Add Student")
        self.submit_button.clicked.connect(self.add_student)
        layout.addWidget(self.submit_button)

        self.setLayout(layout)

    def add_student(self):
        """Add new student to database"""
        name = self.name_field.text()
        course = self.course_field.currentText()
        mobile = self.phone_num_field.text()

        connection = DataBaseConnection().connect()
        with connection.cursor() as cursor:
            query = "INSERT INTO students (name, course, mobile) VALUES (%s, %s, %s)"
            values = (name, course, mobile)
            cursor.execute(query, values)
        connection.commit()
        connection.close()

        self.accept()
