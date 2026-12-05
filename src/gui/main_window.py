import sys
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QPushButton,
    QLineEdit,
    QLabel,
    QMessageBox,
    QComboBox,
    QFrame,
)
from PySide6.QtCore import Qt

from src.core.calculator_engine import CalculatorEngine
from src.gui.graph_window import GraphWindow
from src.gui.complex_window import ComplexWindow
from src.gui.calculus_window import CalculusWindow


THEMES = {
    "Dark": {
        "bg": "#12131a", "surface": "#1c1e2a", "text": "#f3f4f6", "muted": "#9ca3af",
        "num": "#262938", "num_hover": "#34384c",
        "func": "#1c1f2e", "func_hover": "#2a2e42",
        "op": "#2e2a4a", "op_hover": "#3f3966",
        "accent": "#6366f1", "accent_hover": "#818cf8", "accent_text": "#ffffff",
        "danger": "#dc2626", "danger_hover": "#ef4444", "border": "#32364a",
    },
    "Light": {
        "bg": "#f3f4f6", "surface": "#ffffff", "text": "#111827", "muted": "#6b7280",
        "num": "#ffffff", "num_hover": "#e5e7eb",
        "func": "#e5e7eb", "func_hover": "#d1d5db",
        "op": "#dbeafe", "op_hover": "#bfdbfe",
        "accent": "#2563eb", "accent_hover": "#3b82f6", "accent_text": "#ffffff",
        "danger": "#ef4444", "danger_hover": "#f87171", "border": "#d1d5db",
    },
    "Dracula": {
        "bg": "#282a36", "surface": "#1e1f29", "text": "#f8f8f2", "muted": "#6272a4",
        "num": "#44475a", "num_hover": "#53576e",
        "func": "#343746", "func_hover": "#44475a",
        "op": "#4d3a66", "op_hover": "#624885",
        "accent": "#bd93f9", "accent_hover": "#caa9fa", "accent_text": "#1e1f29",
        "danger": "#ff5555", "danger_hover": "#ff6e6e", "border": "#6272a4",
    },
    "Nord": {
        "bg": "#2e3440", "surface": "#242933", "text": "#eceff4", "muted": "#88c0d0",
        "num": "#3b4252", "num_hover": "#434c5e",
        "func": "#333947", "func_hover": "#434c5e",
        "op": "#4c566a", "op_hover": "#5e6a82",
        "accent": "#88c0d0", "accent_hover": "#8fbcbb", "accent_text": "#2e3440",
        "danger": "#bf616a", "danger_hover": "#d08770", "border": "#4c566a",
    },
    "Cyberpunk": {
        "bg": "#0b0c15", "surface": "#141626", "text": "#00f0ff", "muted": "#ff2a85",
        "num": "#1a1d33", "num_hover": "#252a4a",
        "func": "#121424", "func_hover": "#1e223d",
        "op": "#2d163b", "op_hover": "#432059",
        "accent": "#ff2a85", "accent_hover": "#ff529c", "accent_text": "#ffffff",
        "danger": "#ff003c", "danger_hover": "#ff3366", "border": "#00f0ff",
    },
    "Ocean": {
        "bg": "#071e2d", "surface": "#0b2a3d", "text": "#e6f7ff", "muted": "#7dd3fc",
        "num": "#0f3d57", "num_hover": "#165475",
        "func": "#0b3045", "func_hover": "#124663",
        "op": "#155e75", "op_hover": "#0e7490",
        "accent": "#06b6d4", "accent_hover": "#22d3ee", "accent_text": "#071e2d",
        "danger": "#e11d48", "danger_hover": "#f43f5e", "border": "#176487",
    },
}


class CalculatorWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.engine = CalculatorEngine()
        self.memory = 0.0
        self.history = []
        self.current_theme = "Dark"

        self.graph_window = None
        self.complex_window = None
        self.calculus_window = None

        self.setWindowTitle("Scientific Calculator")
        self.resize(920, 740)

        self.setup_ui()
        self.apply_theme("Dark")

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(18, 16, 18, 18)
        main_layout.setSpacing(12)

        # ---------------- TOOLBAR ----------------
        toolbar = QHBoxLayout()
        toolbar.setSpacing(8)

        self.angle_mode = QComboBox()
        self.angle_mode.addItems(["DEG", "RAD"])
        self.angle_mode.currentTextChanged.connect(self.change_angle_mode)

        toolbar.addWidget(QLabel("Angle:"))
        toolbar.addWidget(self.angle_mode)

        self.theme_combo = QComboBox()
        self.theme_combo.addItems(list(THEMES.keys()))
        self.theme_combo.currentTextChanged.connect(self.apply_theme)

        toolbar.addWidget(QLabel("Theme:"))
        toolbar.addWidget(self.theme_combo)
        toolbar.addStretch()

        for label, handler in [
            ("📈 Graph", self.open_graph),
            ("🧭 Complex", self.open_complex),
            ("∫ Calculus", self.open_calculus),
        ]:
            btn = QPushButton(label)
            btn.setProperty("role", "func")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(handler)
            toolbar.addWidget(btn)

        main_layout.addLayout(toolbar)

        # ---------------- DISPLAY CARD ----------------
        display_frame = QFrame()
        display_frame.setObjectName("displayCard")
        display_layout = QVBoxLayout(display_frame)
        display_layout.setContentsMargins(14, 10, 14, 10)
        display_layout.setSpacing(4)

        self.history_display = QLineEdit()
        self.history_display.setObjectName("historyDisplay")
        self.history_display.setReadOnly(True)
        self.history_display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.history_display.setPlaceholderText("History")
        display_layout.addWidget(self.history_display)

        self.display = QLineEdit("0")
        self.display.setObjectName("mainDisplay")
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setMinimumHeight(58)
        display_layout.addWidget(self.display)

        main_layout.addWidget(display_frame)

        # ---------------- MEMORY ROW ----------------
        memory_layout = QHBoxLayout()
        memory_layout.setSpacing(8)
        for text, fn in [
            ("MC", self.memory_clear),
            ("MR", self.memory_recall),
            ("M+", self.memory_add),
            ("M-", self.memory_subtract),
            ("MS", self.memory_store),
        ]:
            btn = QPushButton(text)
            btn.setProperty("role", "func")
            btn.setMinimumHeight(34)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(fn)
            memory_layout.addWidget(btn)

        main_layout.addLayout(memory_layout)

        # ---------------- KEYPAD GRID ----------------
        grid = QGridLayout()
        grid.setSpacing(8)

        # Format: (label, callback, role)
        buttons = [
            [
                ("C", self.clear, "danger"),
                ("⌫", self.backspace, "danger"),
                ("(", lambda: self.add_text("("), "op"),
                (")", lambda: self.add_text(")"), "op"),
                ("÷", lambda: self.add_text("÷"), "op"),
            ],
            [
                ("sin", lambda: self.add_function("sin("), "func"),
                ("cos", lambda: self.add_function("cos("), "func"),
                ("7", lambda: self.add_text("7"), "num"),
                ("8", lambda: self.add_text("8"), "num"),
                ("9", lambda: self.add_text("9"), "num"),
            ],
            [
                ("sin⁻¹", lambda: self.add_function("asin("), "func"),
                ("cos⁻¹", lambda: self.add_function("acos("), "func"),
                ("4", lambda: self.add_text("4"), "num"),
                ("5", lambda: self.add_text("5"), "num"),
                ("6", lambda: self.add_text("6"), "num"),
            ],
            [
                ("sinh", lambda: self.add_function("sinh("), "func"),
                ("cosh", lambda: self.add_function("cosh("), "func"),
                ("1", lambda: self.add_text("1"), "num"),
                ("2", lambda: self.add_text("2"), "num"),
                ("3", lambda: self.add_text("3"), "num"),
            ],
            [
                ("log", lambda: self.add_function("log10("), "func"),
                ("ln", lambda: self.add_function("ln("), "func"),
                ("0", lambda: self.add_text("0"), "num"),
                (".", lambda: self.add_text("."), "num"),
                ("×", lambda: self.add_text("×"), "op"),
            ],
            [
                ("tan", lambda: self.add_function("tan("), "func"),
                ("tan⁻¹", lambda: self.add_function("atan("), "func"),
                ("x²", lambda: self.add_text("^2"), "func"),
                ("xʸ", lambda: self.add_text("^"), "func"),
                ("−", lambda: self.add_text("−"), "op"),
            ],
            [
                ("tanh", lambda: self.add_function("tanh("), "func"),
                ("√", lambda: self.add_function("sqrt("), "func"),
                ("eˣ", lambda: self.add_function("exp("), "func"),
                ("10ˣ", lambda: self.add_function("10^("), "func"),
                ("+", lambda: self.add_text("+"), "op"),
            ],
            [
                ("abs", lambda: self.add_function("abs("), "func"),
                ("n!", lambda: self.add_text("!"), "func"),
                ("%", lambda: self.add_text("%"), "func"),
                ("π", lambda: self.add_text("π"), "func"),
                ("e", lambda: self.add_text("e"), "func"),
            ],
        ]

        for row, button_row in enumerate(buttons):
            for col, (text, fn, role) in enumerate(button_row):
                btn = QPushButton(text)
                btn.setProperty("role", role)
                btn.setMinimumHeight(48)
                btn.setCursor(Qt.CursorShape.PointingHandCursor)
                btn.clicked.connect(fn)
                grid.addWidget(btn, row, col)

        equal_btn = QPushButton("=")
        equal_btn.setProperty("role", "accent")
        equal_btn.setMinimumHeight(52)
        equal_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        equal_btn.clicked.connect(self.calculate)
        grid.addWidget(equal_btn, 8, 0, 1, 5)

        main_layout.addLayout(grid)

    # ---------------- KEYBOARD SUPPORT ----------------
    def keyPressEvent(self, event):
        key = event.key()
        text = event.text()

        if key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.calculate()
        elif key == Qt.Key.Key_Backspace:
            self.backspace()
        elif key == Qt.Key.Key_Escape:
            self.clear()
        elif text in "0123456789.+-*/()^%!":
            mapping = {"*": "×", "/": "÷", "-": "−"}
            self.add_text(mapping.get(text, text))
        else:
            super().keyPressEvent(event)

    # ---------------- CALCULATOR LOGIC ----------------
    def _reset_if_needed(self) -> str:
        current = self.display.text()
        if current == "0" or current.startswith("Error"):
            return ""
        return current

    def add_text(self, text: str):
        current = self._reset_if_needed()
        # Keep leading 0 if user types a decimal point
        if not current and text == ".":
            current = "0"
        self.display.setText(current + text)

    def add_function(self, function: str):
        current = self._reset_if_needed()
        self.display.setText(current + function)

    def clear(self):
        self.display.setText("0")

    def backspace(self):
        current = self.display.text()
        if len(current) <= 1 or current.startswith("Error"):
            self.display.setText("0")
        else:
            self.display.setText(current[:-1])

    def calculate(self):
        expression = self.display.text()
        if not expression or expression == "0" or expression.startswith("Error"):
            return

        result = str(self.engine.calculate(expression))
        self.history.append(f"{expression} = {result}")
        self.history_display.setText(f"{expression} =")
        self.display.setText(result)

    def change_angle_mode(self, mode: str):
        self.engine.set_angle_mode(mode)

    # ---------------- MEMORY ----------------
    def get_numeric_display(self) -> float:
        try:
            return float(self.display.text())
        except ValueError:
            return 0.0

    def memory_clear(self):
        self.memory = 0.0

    def memory_recall(self):
        val = str(int(self.memory) if self.memory.is_integer() else self.memory)
        self.display.setText(val)

    def memory_add(self):
        self.memory += self.get_numeric_display()

    def memory_subtract(self):
        self.memory -= self.get_numeric_display()

    def memory_store(self):
        self.memory = self.get_numeric_display()

    # ---------------- SUB-WINDOWS ----------------
    def _open_subwindow(self, attr_name, window_cls):
        win = getattr(self, attr_name)
        if win is None:
            win = window_cls()
            win.setWindowFlag(Qt.WindowType.Window)
            setattr(self, attr_name, win)
        win.setStyleSheet(self.styleSheet())
        win.show()
        win.raise_()
        win.activateWindow()

    def open_graph(self):
        self._open_subwindow("graph_window", GraphWindow)

    def open_complex(self):
        self._open_subwindow("complex_window", ComplexWindow)

    def open_calculus(self):
        self._open_subwindow("calculus_window", CalculusWindow)

    # ---------------- THEME ENGINE ----------------
    def apply_theme(self, theme_name: str):
        if theme_name not in THEMES:
            return

        self.current_theme = theme_name
        t = THEMES[theme_name]

        qss = f"""
            QMainWindow, QWidget, QDialog {{
                background-color: {t['bg']};
                color: {t['text']};
                font-family: "Segoe UI", "Inter", sans-serif;
            }}
            QFrame#displayCard {{
                background-color: {t['surface']};
                border: 1px solid {t['border']};
                border-radius: 14px;
            }}
            QLineEdit#historyDisplay {{
                background: transparent;
                border: none;
                color: {t['muted']};
                font-size: 14px;
            }}
            QLineEdit#mainDisplay {{
                background: transparent;
                border: none;
                color: {t['text']};
                font-size: 32px;
                font-weight: bold;
            }}
            QLineEdit, QComboBox, QDoubleSpinBox {{
                background-color: {t['surface']};
                color: {t['text']};
                border: 1px solid {t['border']};
                border-radius: 8px;
                padding: 6px 10px;
                font-size: 14px;
            }}
            QPushButton {{
                background-color: {t['num']};
                color: {t['text']};
                border: 1px solid {t['border']};
                border-radius: 10px;
                padding: 8px 12px;
                font-size: 15px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background-color: {t['num_hover']};
            }}
            QPushButton[role="func"] {{
                background-color: {t['func']};
                font-size: 14px;
            }}
            QPushButton[role="func"]:hover {{
                background-color: {t['func_hover']};
            }}
            QPushButton[role="op"] {{
                background-color: {t['op']};
                font-size: 16px;
            }}
            QPushButton[role="op"]:hover {{
                background-color: {t['op_hover']};
            }}
            QPushButton[role="accent"] {{
                background-color: {t['accent']};
                color: {t['accent_text']};
                border: none;
                font-size: 20px;
                font-weight: bold;
            }}
            QPushButton[role="accent"]:hover {{
                background-color: {t['accent_hover']};
            }}
            QPushButton[role="danger"] {{
                background-color: {t['danger']};
                color: #ffffff;
                border: none;
            }}
            QPushButton[role="danger"]:hover {{
                background-color: {t['danger_hover']};
            }}
        """

        self.setStyleSheet(qss)

        # Sync theme to any open sub-windows
        for attr in ("graph_window", "complex_window", "calculus_window"):
            win = getattr(self, attr)
            if win is not None:
                win.setStyleSheet(qss)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalculatorWindow()
    window.show()
    sys.exit(app.exec())