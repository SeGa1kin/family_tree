
import sys
from PySide6.QtWidgets import QApplication, QMessageBox
from functions import create_window


def main():
    print("Запуск приложения Моя Родословная...")

    app = QApplication(sys.argv)
    
    window = create_window()
    window.show()

    return app.exec()

if __name__ == "__main__":
    sys.exit(main())