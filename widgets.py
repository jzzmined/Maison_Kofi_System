import os
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QIcon, QFont
from PySide6.QtWidgets import (
    QPushButton, QWidget, QHBoxLayout, QVBoxLayout,
    QLineEdit, QFrame, QLabel
)
from constants import COLORS, ASSET_ROOT, APP_FONT_FAMILY
from utils import rounded_pixmap

class IconButton(QPushButton):
    """Icon button for navigation"""
    def __init__(self, icon_path=None, tooltip=""):
        super().__init__()
        if icon_path and os.path.exists(icon_path):
            self.setIcon(QIcon(icon_path))
        self.setIconSize(QSize(28, 28))
        self.setFixedSize(54, 54)
        self.setToolTip(tooltip)
        self.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['white']};
                border: none;
                border-radius: 14px;
            }}
            QPushButton:hover {{
                background: #f5f5f5;
            }}
        """)


class PasswordField(QWidget):
    """Password input field with show/hide toggle"""
    def __init__(self, placeholder="Password"):
        super().__init__()

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Input
        self.input = QLineEdit()
        self.input.setPlaceholderText(placeholder)
        self.input.setEchoMode(QLineEdit.EchoMode.Password)

        # Eye button
        self.btn = QPushButton(self.input)
        self.btn.setFixedSize(32, 32)
        self.btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn.setFlat(True)
        self.btn.setStyleSheet("""
            QPushButton {
                border: none; 
                padding: 0;
                background: transparent;
            }
            QPushButton:hover {
                background: rgba(0, 0, 0, 0.05);
                border-radius: 4px;
            }
        """)

        # Load icons
        eye = os.path.join(ASSET_ROOT, "view.png")
        eye_off = os.path.join(ASSET_ROOT, "hide.png")
        self.icon_show = QIcon(eye)
        self.icon_hide = QIcon(eye_off)
        self.btn.setIcon(self.icon_hide)
        self.btn.setIconSize(QSize(20, 20))

        layout.addWidget(self.input)
        self.btn.clicked.connect(self.toggle_visibility)
        self.input.textChanged.connect(self._update_button_position)

    def _update_button_position(self):
        padding = 5
        button_x = self.input.width() - self.btn.width() - padding
        button_y = (self.input.height() - self.btn.height()) // 2
        self.btn.move(button_x, button_y)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._update_button_position()

    def showEvent(self, event):
        super().showEvent(event)
        self._update_button_position()

    def toggle_visibility(self):
        if self.input.echoMode() == QLineEdit.EchoMode.Password:
            self.input.setEchoMode(QLineEdit.EchoMode.Normal)
            self.btn.setIcon(self.icon_show)
        else:
            self.input.setEchoMode(QLineEdit.EchoMode.Password)
            self.btn.setIcon(self.icon_hide)

    def text(self):
        return self.input.text()

    def setText(self, text):
        self.input.setText(text)


class CoffeeCard(QFrame):
    """Product card widget for menu display"""
    def __init__(self, image_path, name, price, category, add_callback):
        super().__init__()
        self.setFixedSize(240, 300)
        self.setStyleSheet(f"""
            QFrame {{ 
                border-radius: 14px; 
                background: {COLORS['white']}; 
            }}
        """)

        self.name = name
        self.price = price
        self.category = category
        self.add_callback = add_callback

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        self.img_label = QLabel()
        self.img_label.setFixedSize(220, 170)
        size = QSize(220, 170)
        pix = rounded_pixmap(image_path, size, radius=15)
        self.img_label.setPixmap(pix)
        self.img_label.setAlignment(Qt.AlignCenter)
        self.img_label.setStyleSheet("background: transparent;")
        layout.addWidget(self.img_label)

        name_lbl = QLabel(name)
        name_lbl.setAlignment(Qt.AlignCenter)
        name_lbl.setFixedHeight(25)
        name_lbl.setStyleSheet(
            f"font-weight: 600; font-size: 13px; font-family: {APP_FONT_FAMILY}; color: {COLORS['dark_brown']};")
        layout.addWidget(name_lbl)

        self.add_btn = QPushButton(f"₱ {price:.0f}")
        self.add_btn.setFixedHeight(45)
        self.add_btn.setCursor(Qt.PointingHandCursor)
        self.add_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                padding: 8px 14px;
                border-radius: 14px;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background: #6a402f;
            }}
        """)
        self.add_btn.clicked.connect(lambda: self.add_callback(self.name, self.price))
        layout.addWidget(self.add_btn)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.add_callback(self.name, self.price)