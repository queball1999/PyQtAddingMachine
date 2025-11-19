from PySide6.QtWidgets import QPushButton
from PySide6.QtGui import QFont

class KeyButton(QPushButton):
    """A simple styled keypad button."""
    def __init__(self, label, callback):
        super().__init__(label)
        self.callback = callback
        self.setFont(QFont("Courier", 16))
        self.setFixedSize(70, 50)
        self.clicked.connect(self.on_press)

    def on_press(self):
        self.callback(self.text())