# Authentication Windows (Login, Register, Forgot Password)
# MODIFIED: Added password validation while maintaining EXACT original design spacing

from PySide6.QtCore import Signal, Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QPushButton, QLineEdit, QMessageBox, QWidget
)
from mysql.connector import Error
from constants import COLORS, APP_FONT_FAMILY
from widgets import PasswordField
from utils import show_message


# LogIn
class LoginWindow(QDialog):
    login_success = Signal(str)

    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Login")
        self.setFixedSize(500, 400)  # KEPT ORIGINAL SIZE
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['light_bg']};
                border-radius: 15px;
            }}
        """)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)  # KEPT ORIGINAL MARGINS
        layout.setSpacing(25)  # KEPT ORIGINAL SPACING

        title = QLabel("Login")
        title.setFont(QFont(APP_FONT_FAMILY, 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color: {COLORS['dark_brown']};")
        layout.addWidget(title)

        form = QFormLayout()
        form.setSpacing(20)  # KEPT ORIGINAL SPACING
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)

        # Username - UNCHANGED
        username_label = QLabel("Username:")
        username_label.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        username_label.setStyleSheet(f"color: {COLORS['dark_brown']};")
        username_label.setFixedWidth(100)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter username")
        self.username_input.setFixedHeight(45)
        self.username_input.setStyleSheet(f"""
            QLineEdit {{
                padding: 10px 15px;
                border-radius: 8px;
                border: 2px solid {COLORS['dark_brown']};
                background: white;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['dark_brown']};
            }}
        """)
        form.addRow(username_label, self.username_input)

        # Password - WITH MODIFICATIONS
        password_label = QLabel("Password:")
        password_label.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        password_label.setStyleSheet(f"color: {COLORS['dark_brown']};")
        password_label.setFixedWidth(100)

        password_container = QWidget()
        password_layout = QVBoxLayout(password_container)
        password_layout.setContentsMargins(0, 0, 0, 0)
        password_layout.setSpacing(5)  # TIGHT SPACING - matches original design

        self.password_input = PasswordField("Enter password")
        self.password_input.input.setFixedHeight(45)
        self.password_input.input.setStyleSheet(f"""
            QLineEdit {{
                padding: 10px 45px 10px 15px;
                border-radius: 8px;
                border: 2px solid {COLORS['dark_brown']};
                background: white;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['dark_brown']};
            }}
        """)
        password_layout.addWidget(self.password_input)

        # ✏️ NEW: Password error label (compact, hidden by default)
        self.password_error_label = QLabel("")
        self.password_error_label.setWordWrap(True)
        self.password_error_label.setStyleSheet(f"""
            QLabel {{
                color: {COLORS['accent_red']};
                background: rgba(147, 17, 6, 0.08);
                border: 1px solid {COLORS['accent_red']};
                border-radius: 5px;
                font-family: {APP_FONT_FAMILY};
                font-size: 9px;
                padding: 6px 8px;
                margin: 0px;
            }}
        """)
        self.password_error_label.setVisible(False)  # Hidden until needed
        password_layout.addWidget(self.password_error_label)

        # ✏️ MODIFIED: "Forgot Password?" link - right aligned, minimal spacing
        forgot_row = QHBoxLayout()
        forgot_row.setContentsMargins(0, 3, 0, 0)  # Minimal top margin
        forgot_row.setSpacing(0)
        forgot_row.addStretch()  # Push to right

        forgot_password_link = QLabel('<a href="#" style="color: #704214; text-decoration: none;">Forgot Password?</a>')
        forgot_password_link.setFont(QFont(APP_FONT_FAMILY, 11))  # KEPT ORIGINAL SIZE
        forgot_password_link.setStyleSheet("background: transparent;")
        forgot_password_link.setCursor(Qt.CursorShape.PointingHandCursor)
        forgot_password_link.linkActivated.connect(self.open_forgot_password)

        forgot_row.addWidget(forgot_password_link)
        password_layout.addLayout(forgot_row)

        form.addRow(password_label, password_container)
        layout.addLayout(form)

        # Buttons - UNCHANGED
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)

        register_btn = QPushButton("Register")
        register_btn.setFixedHeight(45)
        register_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        register_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['warm_beige']};
                color: {COLORS['dark_brown']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 8px;
                padding: 10px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
            }}
        """)
        register_btn.clicked.connect(self.open_register)

        login_btn = QPushButton("Login")
        login_btn.setFixedHeight(45)
        login_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        login_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 8px;
                padding: 10px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['warm_beige']};
                border-color: {COLORS['dark_brown']};
            }}
        """)
        login_btn.clicked.connect(self.attempt_login)
        login_btn.setDefault(True)

        btn_layout.addWidget(register_btn)
        btn_layout.addWidget(login_btn)
        layout.addLayout(btn_layout)

    # ✏️ NEW: Password validation method
    def validate_password_strength(self, password):
        """
        Validate password strength and return list of missing requirements.
        Returns: (is_valid: bool, errors: list[str])
        """
        errors = []

        # Check minimum length
        if len(password) < 8:
            errors.append("• At least 8 characters")

        # Check for lowercase letter
        if not any(c.islower() for c in password):
            errors.append("• At least one lowercase letter (a-z)")

        # Check for uppercase letter
        if not any(c.isupper() for c in password):
            errors.append("• At least one uppercase letter (A-Z)")

        # Check for digit
        if not any(c.isdigit() for c in password):
            errors.append("• At least one number (0-9)")

        # Check for special character
        import string
        if not any(c in string.punctuation for c in password):
            errors.append("• At least one special character (!@#$%^&*)")

        # Check for combination of letters and numbers
        has_letter = any(c.isalpha() for c in password)
        has_number = any(c.isdigit() for c in password)
        if not (has_letter and has_number):
            errors.append("• Combination of letters and numbers")

        is_valid = len(errors) == 0
        return is_valid, errors

    # ✏️ MODIFIED: Added password validation
    def attempt_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        if not username or not password:
            QMessageBox.warning(self, "Input Error", "Please enter both username and password.")
            return

        # ✏️ NEW: Validate password strength
        is_valid, errors = self.validate_password_strength(password)

        if not is_valid:
            # Show errors in compact label
            error_text = "\n".join(errors)
            self.password_error_label.setText(error_text)
            self.password_error_label.setVisible(True)

            # Show detailed message box
            error_message = "Password does not meet security requirements:\n\n" + "\n".join(errors)
            error_message += "\n\nPlease use a stronger password."
            QMessageBox.warning(self, "Weak Password", error_message)
            return

        # Hide error label if validation passed
        self.password_error_label.setVisible(False)

        # Original database check - UNCHANGED
        try:
            cursor = self.db.connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM cashiers WHERE username = %s AND password = %s", (username, password))
            user = cursor.fetchone()
            cursor.close()

            if user:
                QMessageBox.information(self, "Success", f"Welcome, {username}!")
                self.login_success.emit(username)
                self.accept()
            else:
                QMessageBox.warning(self, "Login Failed", "Invalid username or password.")
        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Login failed: {e}")

    def open_register(self):
        register = RegisterWindow(self.db)
        if register.exec() == QDialog.DialogCode.Accepted:
            self.username_input.setText(register.registered_username)

    def open_forgot_password(self):
        forgot_dialog = ForgotPasswordWindow(self.db)
        forgot_dialog.exec()


# Register
class RegisterWindow(QDialog):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.registered_username = ""
        self.setWindowTitle("Register")
        self.setFixedSize(600, 450)  # KEPT ORIGINAL SIZE
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['light_bg']};
                border-radius: 15px;
            }}
        """)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)  # KEPT ORIGINAL
        layout.setSpacing(20)  # KEPT ORIGINAL

        title = QLabel("Register")
        title.setFont(QFont(APP_FONT_FAMILY, 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color: {COLORS['dark_brown']};")
        layout.addWidget(title)

        form = QFormLayout()
        form.setSpacing(20)  # KEPT ORIGINAL
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        form.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.ExpandingFieldsGrow)

        # Username - UNCHANGED
        username_label = QLabel("Username:")
        username_label.setFont(QFont(APP_FONT_FAMILY, 10, QFont.Weight.Bold))
        username_label.setStyleSheet(f"color: {COLORS['dark_brown']};")
        username_label.setFixedWidth(140)

        self.username = QLineEdit()
        self.username.setPlaceholderText("Input username")
        self.username.setFixedHeight(45)
        self.username.setStyleSheet(self._input_style())
        form.addRow(username_label, self.username)

        # Password - WITH ERROR LABEL
        password_label = QLabel("Password:")
        password_label.setFont(QFont(APP_FONT_FAMILY, 10, QFont.Weight.Bold))
        password_label.setStyleSheet(f"color: {COLORS['dark_brown']};")
        password_label.setFixedWidth(140)

        # ✏️ NEW: Password container for error display
        password_container = QWidget()
        password_container_layout = QVBoxLayout(password_container)
        password_container_layout.setContentsMargins(0, 0, 0, 0)
        password_container_layout.setSpacing(5)  # Tight spacing

        self.password_input = PasswordField("Enter password")
        self.password_input.input.setFixedHeight(45)
        self.password_input.input.setStyleSheet(self._input_style())
        password_container_layout.addWidget(self.password_input)

        # ✏️ NEW: Compact password error label
        self.password_error_label = QLabel("")
        self.password_error_label.setWordWrap(True)
        self.password_error_label.setStyleSheet(f"""
            QLabel {{
                color: {COLORS['accent_red']};
                background: rgba(147, 17, 6, 0.08);
                border: 1px solid {COLORS['accent_red']};
                border-radius: 5px;
                font-family: {APP_FONT_FAMILY};
                font-size: 9px;
                padding: 6px 8px;
            }}
        """)
        self.password_error_label.setVisible(False)
        password_container_layout.addWidget(self.password_error_label)

        form.addRow(password_label, password_container)

        # Confirm Password - UNCHANGED
        confirm_label = QLabel("Confirm Password:")
        confirm_label.setFont(QFont(APP_FONT_FAMILY, 10, QFont.Weight.Bold))
        confirm_label.setStyleSheet(f"color: {COLORS['dark_brown']};")
        confirm_label.setFixedWidth(140)

        self.confirm_password_input = PasswordField("Confirm password")
        self.confirm_password_input.input.setFixedHeight(45)
        self.confirm_password_input.input.setStyleSheet(self._input_style())
        form.addRow(confirm_label, self.confirm_password_input)

        layout.addLayout(form)

        # Buttons - UNCHANGED
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedHeight(45)
        cancel_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        cancel_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['warm_beige']};
                color: {COLORS['dark_brown']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 8px;
                padding: 10px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
            }}
        """)
        cancel_btn.clicked.connect(self.reject)

        ok_btn = QPushButton("Register")
        ok_btn.setFixedHeight(45)
        ok_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        ok_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 8px;
                padding: 10px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['warm_beige']};
                border-color: {COLORS['dark_brown']};
            }}
        """)
        ok_btn.clicked.connect(self.attempt_register)

        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(ok_btn)
        layout.addLayout(btn_layout)

    def _input_style(self):
        return f"""
            QLineEdit {{
                padding: 10px 45px 10px 15px;
                border-radius: 8px;
                border: 2px solid {COLORS['dark_brown']};
                background: white;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['dark_brown']};
            }}
        """

    # ✏️ NEW: Password validation (same as LoginWindow)
    def validate_password_strength(self, password):
        """Validate password strength and return list of missing requirements."""
        errors = []

        if len(password) < 8:
            errors.append("• At least 8 characters")

        if not any(c.islower() for c in password):
            errors.append("• At least one lowercase letter (a-z)")

        if not any(c.isupper() for c in password):
            errors.append("• At least one uppercase letter (A-Z)")

        if not any(c.isdigit() for c in password):
            errors.append("• At least one number (0-9)")

        import string
        if not any(c in string.punctuation for c in password):
            errors.append("• At least one special character (!@#$%^&*)")

        has_letter = any(c.isalpha() for c in password)
        has_number = any(c.isdigit() for c in password)
        if not (has_letter and has_number):
            errors.append("• Combination of letters and numbers")

        is_valid = len(errors) == 0
        return is_valid, errors

    # ✏️ MODIFIED: Added validation
    def attempt_register(self):
        user = self.username.text().strip()
        password = self.password_input.input.text()
        confirm = self.confirm_password_input.input.text()

        if not user or not password or not confirm:
            QMessageBox.warning(self, "Input Error", "All fields are required.")
            return

        if password != confirm:
            QMessageBox.warning(self, "Mismatch", "Passwords do not match.")
            return

        # ✏️ NEW: Validate password strength
        is_valid, errors = self.validate_password_strength(password)

        if not is_valid:
            # Show in compact error label
            error_text = "\n".join(errors)
            self.password_error_label.setText(error_text)
            self.password_error_label.setVisible(True)

            # Show message box
            error_message = "Password does not meet security requirements:\n\n" + "\n".join(errors)
            error_message += "\n\nPlease choose a stronger password."
            QMessageBox.warning(self, "Weak Password", error_message)
            return

        # Hide error if valid
        self.password_error_label.setVisible(False)

        # Original registration logic - UNCHANGED
        try:
            cursor = self.db.connection.cursor()
            cursor.execute(
                "INSERT INTO cashiers (username, password) VALUES (%s, %s)",
                (user, password)
            )
            self.db.connection.commit()
            cursor.close()

            self.registered_username = user
            show_message(self, "Success", "Registration successful!")
            self.accept()

        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Registration failed: {e}")


class ForgotPasswordWindow(QDialog):
    """Password recovery dialog - COMPLETELY UNCHANGED"""

    def __init__(self, db):
        super().__init__()
        self.db = db
        self.setWindowTitle("Forgot Password")
        self.setFixedSize(450, 300)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['light_bg']};
                border-radius: 15px;
            }}
        """)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Title
        title = QLabel("Password Recovery")
        title.setFont(QFont(APP_FONT_FAMILY, 20, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color: {COLORS['dark_brown']};")
        layout.addWidget(title)

        # Instructions
        instructions = QLabel("Enter your username to recover your password:")
        instructions.setFont(QFont(APP_FONT_FAMILY, 12))
        instructions.setAlignment(Qt.AlignmentFlag.AlignCenter)
        instructions.setStyleSheet(f"color: {COLORS['dark_brown']};")
        instructions.setWordWrap(True)
        layout.addWidget(instructions)

        # Username input
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setFixedHeight(45)
        self.username_input.setStyleSheet(f"""
            QLineEdit {{
                padding: 10px 15px;
                border-radius: 8px;
                border: 2px solid {COLORS['dark_brown']};
                background: white;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['dark_brown']};
            }}
        """)
        layout.addWidget(self.username_input)

        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedHeight(45)
        cancel_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        cancel_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['warm_beige']};
                color: {COLORS['dark_brown']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 8px;
                padding: 10px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
            }}
        """)
        cancel_btn.clicked.connect(self.reject)

        recover_btn = QPushButton("Recover Password")
        recover_btn.setFixedHeight(45)
        recover_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        recover_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 8px;
                padding: 10px 20px;
            }}
            QPushButton:hover {{
                background: #5a4233;
            }}
        """)
        recover_btn.clicked.connect(self.recover_password)
        recover_btn.setDefault(True)

        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(recover_btn)
        layout.addLayout(btn_layout)

    def recover_password(self):
        username = self.username_input.text().strip()

        if not username:
            QMessageBox.warning(self, "Input Error", "Please enter your username.")
            return

        try:
            cursor = self.db.connection.cursor(dictionary=True)
            cursor.execute("SELECT password FROM cashiers WHERE username = %s", (username,))
            user = cursor.fetchone()
            cursor.close()

            if user:
                QMessageBox.information(
                    self,
                    "Password Recovery",
                    f"Your password is: {user['password']}\n\nPlease write it down and keep it safe."
                )
                self.accept()
            else:
                QMessageBox.warning(self, "Not Found", "Username not found in the system.")
        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Recovery failed: {e}")