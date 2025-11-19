from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QPalette, QColor

class DisplayWidget(QLabel):
    """Black 8-bit style calculator display."""
    def __init__(self):
        super().__init__("0")
        self.setFixedHeight(60)
        self.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.setFont(QFont("Courier", 28, QFont.Bold))

        # Set Colors
        background_color = QColor(0, 0, 0)
        text_color = QColor(0, 255, 180)
        palette = self.palette()
        palette.setColor(QPalette.Window, background_color)
        palette.setColor(QPalette.WindowText, text_color)
        self.setPalette(palette)
        self.setAutoFillBackground(True)

    def update_value(self, value: str):
        self.setText(value)