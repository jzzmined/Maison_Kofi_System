import sys
from PySide6.QtWidgets import (QApplication, QWidget, QVBoxLayout,
                            QStackedWidget, QDialog, QMessageBox)
from PySide6.QtGui import QFont
from CoffeeSys_Database import Database
from constants import APP_FONT_FAMILY, COLORS, PRODUCTS
from welcome_screen import WelcomeScreen
from auth_windows import LoginWindow
from order_window import OrderWindow
from sales_window import SalesWindow
from stocks_window import StocksWindow

# Main Window (GUI)
class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        # Initialize database
        self.db = Database(
            host="localhost",
            user="root",
            password="",
            database="CoffeeShopSystem_DB"
        )

        # Connect to database
        if not self.db.connect():
            QMessageBox.critical(
                None,
                "Database Connection Error",
                "Failed to connect to the database.\n\n"
                "Please check:\n"
                "• MySQL server is running\n"
                "• Database 'CoffeeShopSystem_DB' exists\n"
                "• Username and password are correct\n\n"
                "The application will now close."
            )
            sys.exit(1)

        # Seed initial products
        self.db.seed_initial_products(PRODUCTS)

        # Window setup
        self.setWindowTitle("Maison Kofi")
        self.resize(1366, 768)
        self.setMinimumSize(1024, 768)

        # Create stacked widget for screen navigation
        self.stacked_widget = QStackedWidget()

        # Welcome screen
        self.welcome_screen = WelcomeScreen()
        self.welcome_screen.proceed_btn.clicked.connect(self.show_login)
        self.stacked_widget.addWidget(self.welcome_screen)
        self.stacked_widget.setCurrentIndex(0)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.stacked_widget)

    def show_login(self):
        """Show login dialog"""
        login = LoginWindow(self.db)
        login.login_success.connect(self.on_login_success)
        result = login.exec()

        if result == QDialog.Rejected:
            self.stacked_widget.setCurrentIndex(0)

    def on_login_success(self, cashier_name):
        """Handle successful login"""
        self.cashier_name = cashier_name

        # Remove old windows if they exist
        if self.stacked_widget.count() > 1:
            while self.stacked_widget.count() > 1:
                widget = self.stacked_widget.widget(1)
                self.stacked_widget.removeWidget(widget)
                widget.deleteLater()

        # Create fresh windows
        self.order_window = OrderWindow(self, cashier_name)
        self.sales_window = SalesWindow(self, cashier_name)
        self.stocks_window = StocksWindow(self, cashier_name)

        # Add to stacked widget
        self.stacked_widget.addWidget(self.order_window)
        self.stacked_widget.addWidget(self.sales_window)
        self.stacked_widget.addWidget(self.stocks_window)

        # Show order window
        self.stacked_widget.setCurrentWidget(self.order_window)

    def show_welcome(self):
        """Navigate to welcome screen"""
        self.stacked_widget.setCurrentIndex(0)

    def show_order(self):
        """Navigate to order window"""
        self.stacked_widget.setCurrentIndex(1)

    def show_sales(self, cashier_name=None):
        """Navigate to sales window"""
        if cashier_name:
            self.current_cashier = cashier_name
        self.stacked_widget.setCurrentWidget(self.sales_window)

    def show_stocks(self, cashier_name=None):
        """Navigate to stocks window"""
        if cashier_name:
            self.current_cashier = cashier_name
        self.stacked_widget.setCurrentWidget(self.stocks_window)

def main():
    """Application entry point"""
    app = QApplication(sys.argv)

    # Set global stylesheet
    app.setStyleSheet(f"""
        QWidget {{
            font-family: {APP_FONT_FAMILY};
            color: {COLORS['dark_brown']};
        }}
    """)

    # show Main Window
    window = MainWindow()
    window.show()
    window.showMaximized()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()