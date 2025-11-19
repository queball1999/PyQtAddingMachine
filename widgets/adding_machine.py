from PySide6.QtWidgets import (
    QWidget, QMainWindow, QGridLayout, QVBoxLayout, QHBoxLayout
)
from widgets.display_widget import DisplayWidget
from widgets.button_widget import KeyButton
from widgets.receipt_widget import ReceiptWidget

class AddingMachine(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Digital Adding Machine")

        self.current_input = ""
        self.running_total = 0.0

        # Main layout
        container = QWidget()
        layout = QHBoxLayout(container)

        # Left side (display and keypad)
        left_panel = QVBoxLayout()
        self.display = DisplayWidget()
        left_panel.addWidget(self.display)

        # Keypad grid
        keypad_layout = QGridLayout()
        keypad_layout.setSpacing(5)

        # Key layout similar to adding machines
        keys = [
            ["7", "8", "9", "+"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "X"],
            ["0", ".", "=", "C"],
        ]

        for r, row in enumerate(keys):
            for c, key in enumerate(row):
                keypad_layout.addWidget(
                    KeyButton(key, self.handle_keypress), r, c
                )

        left_panel.addLayout(keypad_layout)

        # Right side "receipt tape"
        self.receipt = ReceiptWidget()

        # Add both sides
        layout.addLayout(left_panel, stretch=0)
        layout.addWidget(self.receipt, stretch=1)

        self.setCentralWidget(container)


    # ----- ACTION HANDLERS -----
    def handle_keypress(self, key):
        if key.isdigit() or key == ".":
            self.handle_number(key)
        elif key in ["+", "-", "X"]:
            self.handle_operation(key)
        elif key == "=":
            self.handle_equals()
        elif key == "C":
            self.handle_clear()

    def handle_number(self, num):
        self.current_input += num
        self.display.update_value(self.current_input)

    def handle_operation(self, op):
        """Store number, apply last op immediately, print to receipt."""
        if not self.current_input:
            return

        val = float(self.current_input)
        self.running_total += val
        self.receipt.add_line(f"{val:>10} {op}")

        self.current_input = ""
        self.display.update_value(str(self.running_total))

    def handle_equals(self):
        """Finalize calculation and print result."""
        if self.current_input:
            val = float(self.current_input)
            self.running_total += val
            self.receipt.add_line(f"{val:>10} =")

        self.receipt.add_line(f"TOTAL: {self.running_total:.2f}")
        self.display.update_value(str(self.running_total))

        # Reset input, keep total
        self.current_input = ""

    def handle_clear(self):
        self.current_input = ""
        self.running_total = 0.0
        self.display.update_value("0")
        self.receipt.clear_receipt()