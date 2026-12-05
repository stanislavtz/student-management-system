import sys

from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QTableWidget, QGridLayout


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Manager System")
        self.resize(800, 600)

        file_menu_item = self.menuBar().addMenu("File")
        help_menu_item = self.menuBar().addMenu("Help")

        add_student_action = QAction("Add Student", self)
        file_menu_item.addAction(add_student_action)

        about_action_item = QAction("About", self)
        help_menu_item.addAction(about_action_item)

        grid = QGridLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("id", "Name", "Course", "Mobile"))

        self.setCentralWidget(self.table)





app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
