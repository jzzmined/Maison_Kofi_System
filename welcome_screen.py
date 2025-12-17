"""
Welcome Screen Module
"""
import os
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from constants import COLORS, ASSET_ROOT, WELCOME_BG, APP_FONT_FAMILY


class WelcomeScreen(QWidget):
    """Main welcome/splash screen"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        self.bg_label = QLabel()
        self.bg_label.setAlignment(Qt.AlignCenter)

        bg_path = os.path.join(ASSET_ROOT, WELCOME_BG)
        if os.path.exists(bg_path):
            self.original_pixmap = QPixmap(bg_path)
            self.bg_label.setPixmap(self.original_pixmap)
            self.bg_label.setMinimumSize(500, 500)
        else:
            self.bg_label.setStyleSheet(f"""
                QLabel {{
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 {COLORS['dark_brown']}, 
                        stop:0.5 #5a4233,
                        stop:1 {COLORS['dark_brown']});
                }}
            """)

        content_layout = QVBoxLayout(self.bg_label)
        content_layout.setAlignment(Qt.AlignCenter)
        content_layout.setSpacing(30)
        content_layout.addStretch(8)

        # Continue Button
        self.proceed_btn = QPushButton("Continue")
        self.proceed_btn.setCursor(Qt.PointingHandCursor)
        self.proceed_btn.setFixedSize(250, 60)
        self.proceed_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['warm_beige']};
                color: {COLORS['dark_brown']};
                border: none;
                border-radius: 30px;
                font-family: {APP_FONT_FAMILY};
                font-size: 18px;
                font-weight: 600;
                letter-spacing: 2px;
            }}
            QPushButton:hover {{
                background: {COLORS['light_bg']};
            }}
            QPushButton:pressed {{
                background: #b0a088;
            }}
        """)

        btn_container = QWidget()
        btn_container.setStyleSheet("background: transparent;")
        btn_layout = QHBoxLayout(btn_container)
        btn_layout.addStretch()
        btn_layout.addWidget(self.proceed_btn)
        btn_layout.addStretch()

        content_layout.addWidget(btn_container)
        content_layout.addStretch(2)
        layout.addWidget(self.bg_label)

    def resizeEvent(self, event):
        if hasattr(self, 'original_pixmap') and not self.original_pixmap.isNull():
            scaled_pixmap = self.original_pixmap.scaled(
                self.bg_label.size(),
                Qt.KeepAspectRatioByExpanding,
                Qt.SmoothTransformation
            )
            self.bg_label.setPixmap(scaled_pixmap)
        super().resizeEvent(event)