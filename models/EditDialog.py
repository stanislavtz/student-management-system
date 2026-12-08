from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QPushButton, QComboBox
from database.DataBaseConnection import DataBaseConnection


class EditDialog(QDialog):
    def __init__(self, student_id, name, course, mobile):
        super().__init__()
        self.student_id = student_id
        self.name = name
        self.course = course
        self.mobile = mobile

        self.setWindowTitle("Update Student Data")
        self.resize(300, 200)

        layout = QVBoxLayout()

        self.name_field = QLineEdit()
        self.name_field.setPlaceholderText("Name")
        self.name_field.setText(self.name)

        self.course_field = QComboBox()
        self.course_field.setPlaceholderText("Course")
        courses = ["Mathematics", "Physics", "Chemistry", "History"]
        self.course_field.addItems(courses)
        self.course_field.setCurrentText(self.course)

        self.mobile_field = QLineEdit()
        self.mobile_field.setPlaceholderText("Mobile")
        self.mobile_field.setText(self.mobile)

        submit_btn = QPushButton("Update Student")
        submit_btn.clicked.connect(self.edit_student)

        layout.addWidget(self.name_field)
        layout.addWidget(self.course_field)
        layout.addWidget(self.mobile_field)
        layout.addWidget(submit_btn)

        self.setLayout(layout)

    def edit_student(self):
        name = self.name_field.text()
        course = self.course_field.currentText()
        mobile = self.mobile_field.text()
        student_id = self.student_id

        connection = DataBaseConnection().connect()
        with connection.cursor() as cursor:
            query = "UPDATE students SET name = %s, course = %s, mobile = %s WHERE id = %s"
            values = (name, course, mobile, student_id)
            cursor.execute(query, values)
        connection.commit()
        connection.close()

        self.accept()
