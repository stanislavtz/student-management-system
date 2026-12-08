from PyQt6.QtWidgets import QDialog, QPushButton, QLabel, QGridLayout, QMessageBox
from database.DataBaseConnection import DataBaseConnection


class DeleteDialog(QDialog):
    def __init__(self, window, student_id):
        super().__init__()
        self.window = window
        self.student_id = student_id

        self.setWindowTitle("Delete Student")
        self.resize(300, 100)

        grid = QGridLayout()

        confirmation_text = QLabel("Are you sure you want to delete this student?")

        confirm_btn = QPushButton("Confirm")
        confirm_btn.clicked.connect(self.delete_student)

        reject_btn = QPushButton("Reject")
        reject_btn.clicked.connect(self.reject)

        grid.addWidget(confirmation_text, 0, 0, 1, 2)
        grid.addWidget(confirm_btn, 1, 0)
        grid.addWidget(reject_btn, 1, 1)

        self.setLayout(grid)

    def delete_student(self):
        connection = DataBaseConnection().connect()
        cursor = connection.cursor()
        query = "DELETE FROM students WHERE id = ?"
        values = (self.student_id,)
        cursor.execute(query, values)

        connection.commit()
        cursor.close()
        connection.close()
        self.window.load_data()
        self.accept()

        confirmation_window = QMessageBox()
        confirmation_window.setWindowTitle("Success")
        confirmation_window.setText("This student was successful deleted")
        confirmation_window.exec()
