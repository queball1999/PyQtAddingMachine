import sys
from PySide6.QtWidgets import QApplication

from widgets.adding_machine import AddingMachine


def main():
    app = QApplication(sys.argv)
    window = AddingMachine()
    window.resize(900, 500)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
