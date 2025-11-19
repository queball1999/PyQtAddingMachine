from PySide6.QtWidgets import QPlainTextEdit
from PySide6.QtGui import QFont

class ReceiptWidget(QPlainTextEdit):
    """Text area for the printable 'tape'."""
    def __init__(self):
        super().__init__()
        self.setReadOnly(True)
        self.setFont(QFont("Courier", 12))

    def add_line(self, text: str):
        self.appendPlainText(text)

    def clear_receipt(self):
        self.clear()