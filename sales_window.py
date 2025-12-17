import os
import csv
import datetime
from PySide6.QtCore import Qt, QTimer, QSize
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel,
    QPushButton, QLineEdit, QTableWidget, QTableWidgetItem,
    QComboBox, QHeaderView, QMessageBox, QFileDialog
)
from constants import COLORS, ASSET_ROOT, LOGO_FILE, APP_FONT_FAMILY
from utils import rounded_pixmap, show_message
from widgets import IconButton


class SalesWindow(QWidget):
    """Sales reporting and analytics window"""

    def __init__(self, parent=None, cashier_name=None):
        super().__init__(parent)
        self.main_window = parent
        self.cashier_name = cashier_name
        self._logo_path = os.path.join(ASSET_ROOT, LOGO_FILE)
        self.all_sales_data = []

        if parent and hasattr(parent, 'db'):
            self.db = parent.db
        else:
            from CoffeeSys_Database import Database
            self.db = Database(host="localhost", user="root", password="", database="coffeeshopsystem_db")
            self.db.connect()

        self._setup_ui()
        self.load_sales()

        # Auto-refresh timer
        self.refresh_timer = QTimer(self)
        self.refresh_timer.timeout.connect(self.refresh_sales_data)
        self.refresh_timer.start(3000)  # 3 seconds

    def showEvent(self, event):
        super().showEvent(event)
        self.refresh_sales_data()

    def _setup_ui(self):
        app_font = QFont(APP_FONT_FAMILY, 10)
        self.setFont(app_font)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Navigation Rail
        rail = self._create_navigation_rail()
        main_layout.addWidget(rail)

        # Content Area
        content_frame = self._create_content_area()
        main_layout.addWidget(content_frame, 1)

    def _create_navigation_rail(self):
        """Create navigation sidebar"""
        rail = QFrame()
        rail.setFixedWidth(90)
        rail.setStyleSheet(f"background: {COLORS['warm_beige']};")
        rail_layout = QVBoxLayout(rail)
        rail_layout.setContentsMargins(15, 15, 15, 15)
        rail_layout.setSpacing(100)

        # Logo
        logo = QLabel()
        logo.setAlignment(Qt.AlignCenter)
        if os.path.exists(self._logo_path):
            logo.setPixmap(rounded_pixmap(self._logo_path, QSize(90, 56), radius=20))
        else:
            logo.setText("MK")
            logo.setStyleSheet(f"font-weight: 700; font-size: 22px; color: {COLORS['dark_brown']};")
        rail_layout.addWidget(logo)
        rail_layout.addStretch()

        # Navigation Icons
        icon_paths = [
            ("home.png", "Home"),
            ("menu.png", "Menu"),
            ("sales.png", "Sales"),
            ("stocks.png", "Stocks")
        ]

        for icon_file, tooltip in icon_paths:
            icon_path = os.path.join(ASSET_ROOT, icon_file)
            btn = IconButton(icon_path if os.path.exists(icon_path) else None, tooltip)

            if tooltip == "Home":
                btn.clicked.connect(self.confirm_home_action)
            elif tooltip == "Menu":
                btn.clicked.connect(self.go_to_order)
            elif tooltip == "Stocks":
                btn.clicked.connect(self.go_to_stocks)

            if tooltip == "Sales":
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background: #EBD5AB;
                        border: none;
                        border-radius: 14px;
                    }}
                    QPushButton:hover {{
                        background: {COLORS['light_bg']};
                    }}
                """)

            rail_layout.addWidget(btn)

        rail_layout.addStretch()
        return rail

    def _create_content_area(self):
        """Create main content area"""
        content_frame = QFrame()
        content_frame.setStyleSheet(f"background: {COLORS['light_bg']};")
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        # Title Bar
        title_bar = QFrame()
        title_bar.setFixedHeight(65)
        title_bar.setStyleSheet(f"QFrame {{ background: {COLORS['dark_brown']}; border: none; }}")
        title_layout = QHBoxLayout(title_bar)
        title_layout.setContentsMargins(40, 0, 40, 0)

        title_label = QLabel("Sales Report")
        title_label.setFont(QFont(APP_FONT_FAMILY, 24, QFont.Bold))
        title_label.setStyleSheet(f"color: {COLORS['white']};")
        title_layout.addWidget(title_label)

        content_layout.addWidget(title_bar)

        # Controls Section
        controls_container = self._create_controls()
        content_layout.addWidget(controls_container)

        # Table Section
        table_container = self._create_table()
        content_layout.addWidget(table_container)

        return content_frame

    def _create_controls(self):
        """Create filter and search controls"""
        controls_container = QWidget()
        controls_container.setStyleSheet(f"background: {COLORS['light_bg']};")
        controls_layout = QHBoxLayout(controls_container)
        controls_layout.setContentsMargins(40, 25, 40, 20)
        controls_layout.setSpacing(15)

        # Filter Dropdown
        self.filter_dropdown = QComboBox()
        self.filter_dropdown.addItems(["All Sales", "Daily Report", "Weekly Report", "Monthly Report"])
        self.filter_dropdown.setFixedWidth(300)
        self.filter_dropdown.setFixedHeight(45)
        self.filter_dropdown.setStyleSheet(f"""
            QComboBox {{
                background: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 10px;
                padding: 10px 15px;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
        """)
        self.filter_dropdown.currentTextChanged.connect(self.filter_sales_by_period)
        controls_layout.addWidget(self.filter_dropdown)

        # Search Bar
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Search by Order ID, Item, or Date...")
        self.search_bar.setFixedHeight(45)
        self.search_bar.setStyleSheet(f"""
            QLineEdit {{
                background: {COLORS['white']};
                border: 2px solid {COLORS['warm_beige']};
                border-radius: 12px;
                padding: 10px 20px;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
                color: {COLORS['dark_brown']};
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['dark_brown']};
            }}
        """)
        self.search_bar.textChanged.connect(self.apply_search)
        controls_layout.addWidget(self.search_bar, 1)

        # Export CSV Button
        self.export_btn = QPushButton("Export CSV")
        self.export_btn.setFixedSize(160, 45)
        self.export_btn.setCursor(Qt.PointingHandCursor)
        self.export_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: none;
                border-radius: 12px;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
                font-weight: 600;
                padding: 10px 20px;
            }}
            QPushButton:hover {{ background: #5a4233; }}
            QPushButton:pressed {{ background: #3a2819; }}
        """)
        self.export_btn.clicked.connect(self.export_csv)
        controls_layout.addWidget(self.export_btn)

        return controls_container

    def _create_table(self):
        """Create sales table"""
        table_container = QWidget()
        table_container.setStyleSheet(f"background: {COLORS['light_bg']};")
        table_layout = QVBoxLayout(table_container)
        table_layout.setContentsMargins(20, 20, 20, 20)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Order ID", "Date", "Items", "Total"])

        # Table styling
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)

        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)

        self.table.setStyleSheet(f"""
            QTableWidget {{
                background: {COLORS['white']};
                border-radius: 15px;
                gridline-color: {COLORS['light_bg']};
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
            QTableWidget::item {{
                padding: 12px;
                color: {COLORS['dark_brown']};
            }}
            QTableWidget::item:selected {{
                background: {COLORS['light_bg']};
                color: {COLORS['dark_brown']};
            }}
            QHeaderView::section {{
                background: {COLORS['warm_beige']};
                color: {COLORS['dark_brown']};
                padding: 12px;
                font-family: {APP_FONT_FAMILY};
                font-size: 14px;
                font-weight: 600;
                border: none;
                border-bottom: 2px solid {COLORS['dark_brown']};
            }}
            QHeaderView::section:first {{
                border-top-left-radius: 15px;
            }}
            QHeaderView::section:last {{
                border-top-right-radius: 15px;
            }}
            QTableWidget::item:alternate {{
                background: {COLORS['light_bg']};
            }}
        """)

        table_layout.addWidget(self.table)
        return table_container

    def confirm_home_action(self):
        """Show confirmation dialog for Home button"""
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Logout Confirmation")
        msg_box.setText("Do you want to stay logged in or logout?")
        msg_box.setIcon(QMessageBox.Question)

        stay_btn = msg_box.addButton("Stay Logged In", QMessageBox.AcceptRole)
        logout_btn = msg_box.addButton("Logout", QMessageBox.RejectRole)

        msg_box.setStyleSheet(f"""
            QMessageBox {{ background: {COLORS['white']}; }}
            QLabel {{ color: {COLORS['dark_brown']}; font-family: {APP_FONT_FAMILY}; font-size: 13px; }}
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: none;
                border-radius: 8px;
                padding: 8px 20px;
                font-family: {APP_FONT_FAMILY};
                font-size: 12px;
                min-width: 100px;
            }}
            QPushButton:hover {{ background: #5a4233; }}
        """)
        msg_box.exec()

        if msg_box.clickedButton() == logout_btn:
            if self.main_window:
                if hasattr(self, 'cart'):
                    self.cart.clear()
                    self.refresh_cart()
                self.main_window.show_welcome()
                self.main_window.show_login()

    def go_to_order(self):
        if self.main_window:
            self.main_window.show_order()

    def go_to_stocks(self):
        if self.main_window:
            self.main_window.show_stocks(self.cashier_name)

    def filter_sales_by_period(self, period_text):
        """Filter sales based on dropdown selection"""
        period_map = {
            "All Sales": "all",
            "Daily Report": "daily",
            "Weekly Report": "weekly",
            "Monthly Report": "monthly"
        }
        period = period_map.get(period_text, "all")
        self.load_sales(period)

    def load_sales(self, period="all"):
        """Load sales data from database"""
        try:
            if period == "daily":
                sales = self.db.get_daily_sales()
            elif period == "weekly":
                sales = self.db.get_weekly_sales()
            elif period == "monthly":
                sales = self.db.get_monthly_sales()
            else:
                sales = self.db.get_all_sales()

            self.all_sales_data = []
            for sale in sales:
                order_id = str(sale['order_number']).zfill(4)
                date_str = sale['sale_date'].strftime('%m/%d/%Y')
                items = sale['items']
                total = f"₱ {float(sale['total']):.2f}"
                self.all_sales_data.append((order_id, date_str, items, total))

            self.display_sales_data(self.all_sales_data)

        except Exception as e:
            print(f"❌ Error loading sales: {e}")
            QMessageBox.critical(self, "Database Error", f"Failed to load sales data: {e}")

    def refresh_sales_data(self):
        """Refresh sales data - called automatically by timer"""
        current_filter = self.filter_dropdown.currentText()
        period_map = {
            "All Sales": "all",
            "Daily Report": "daily",
            "Weekly Report": "weekly",
            "Monthly Report": "monthly"
        }
        period = period_map.get(current_filter, "all")
        self.load_sales(period)
        print(f"✅ Sales refreshed at {datetime.datetime.now().strftime('%H:%M:%S')}")

    def display_sales_data(self, sales_data):
        """Display sales data in the table"""
        self.table.setRowCount(0)

        for row_data in sales_data:
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)

            for col, data in enumerate(row_data):
                item = QTableWidgetItem(data)
                item.setFont(QFont(APP_FONT_FAMILY, 12))

                if col in [0, 3]:
                    item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(row_position, col, item)

        for row in range(self.table.rowCount()):
            self.table.setRowHeight(row, 50)

    def apply_search(self):
        """Search and filter table"""
        search_text = self.search_bar.text().lower().strip()

        if not search_text:
            self.display_sales_data(self.all_sales_data)
            return

        filtered_data = []
        for row_data in self.all_sales_data:
            if any(search_text in str(data).lower() for data in row_data):
                filtered_data.append(row_data)

        self.display_sales_data(filtered_data)

    def export_csv(self):
        """Export current table data to CSV"""
        if self.table.rowCount() == 0:
            QMessageBox.information(self, "No Data", "No sales data to export.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export Sales Report",
            f"sales_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            "CSV Files (*.csv)"
        )

        if not file_path:
            return

        try:
            with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)

                # Write headers
                headers = []
                for col in range(self.table.columnCount()):
                    headers.append(self.table.horizontalHeaderItem(col).text())
                writer.writerow(headers)

                # Write data
                for row in range(self.table.rowCount()):
                    row_data = []
                    for col in range(self.table.columnCount()):
                        item = self.table.item(row, col)
                        row_data.append(item.text() if item else "")
                    writer.writerow(row_data)

            show_message(self, "Success", f"CSV exported successfully to:\n{file_path}")
            print(f"✅ CSV exported successfully to: {file_path}")

        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export CSV: {e}")
            print(f"❌ Error exporting CSV: {e}")