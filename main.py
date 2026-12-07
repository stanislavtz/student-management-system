import sys
from PyQt6.QtWidgets import QApplication
from models.MainWindow import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    window.load_data()
    sys.exit(app.exec())
