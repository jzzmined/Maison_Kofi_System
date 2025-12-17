"""
Utility Functions and Helper Classes
"""
from PySide6.QtCore import Qt, QSize, QRectF
from PySide6.QtGui import QPixmap, QPainter, QPainterPath, QColor
from PySide6.QtWidgets import QMessageBox
from constants import COLORS, APP_FONT_FAMILY


def rounded_pixmap(path, size: QSize, radius: int = 10):
    """Create rounded pixmap from image path"""
    pix = QPixmap(path)
    if pix.isNull():
        pix = QPixmap(size)
        pix.fill(QColor(COLORS["light_bg"]))
    else:
        pix = pix.scaled(size, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)

    out = QPixmap(size)
    out.fill(Qt.transparent)

    painter = QPainter(out)
    painter.setRenderHints(QPainter.Antialiasing | QPainter.SmoothPixmapTransform)

    pathp = QPainterPath()
    rect = QRectF(0.0, 0.0, size.width(), size.height())
    pathp.addRoundedRect(rect, radius, radius)
    painter.setClipPath(pathp)

    x_offset = (pix.width() - size.width()) / 2
    y_offset = (pix.height() - size.height()) / 2
    painter.drawPixmap(0.0, 0.0, pix, x_offset, y_offset, size.width(), size.height())
    painter.end()
    return out


def show_message(parent, title, message, icon_type="information"):
    """Show styled message box"""
    msg = QMessageBox(parent)
    msg.setWindowTitle(title)
    msg.setText(message)

    if icon_type == "information":
        msg.setIcon(QMessageBox.Information)
    elif icon_type == "warning":
        msg.setIcon(QMessageBox.Warning)
    elif icon_type == "critical":
        msg.setIcon(QMessageBox.Critical)
    elif icon_type == "question":
        msg.setIcon(QMessageBox.Question)

    msg.setStyleSheet(f"""
        QMessageBox {{
            background-color: {COLORS['white']};
        }}
        QLabel {{
            color: {COLORS['dark_brown']};
            font-family: {APP_FONT_FAMILY};
            font-size: 13px;
            padding: 10px;
        }}
        QPushButton {{
            background: {COLORS['dark_brown']};
            color: {COLORS['white']};
            border: none;
            border-radius: 8px;
            padding: 8px 20px;
            font-family: {APP_FONT_FAMILY};
            font-size: 12px;
            min-width: 80px;
        }}
        QPushButton:hover {{
            background: #5a4233;
        }}
    """)
    return msg.exec()