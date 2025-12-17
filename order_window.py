import os

from PyQt6.QtWidgets import QFileDialog
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel,
    QPushButton, QListWidget, QSpinBox, QScrollArea,
    QGridLayout, QMessageBox, QDialog, QLineEdit, QApplication,
    QFileDialog
)
from CoffeeSys_Database import Database
from constants import COLORS, ASSET_ROOT, LOGO_FILE, APP_FONT_FAMILY
from utils import rounded_pixmap
from widgets import IconButton, CoffeeCard
from dialogs import ConfirmCheckoutDialog, ReceiptWindow


class OrderWindow(QWidget):
    def __init__(self, parent=None, cashier_name=None):
        super().__init__(parent)
        self.main_window = parent
        self.cashier_name = cashier_name
        self.cart = {}
        self._logo_path = os.path.join(ASSET_ROOT, LOGO_FILE)
        self._current_category = "Caffeine"

        if parent and hasattr(parent, 'db'):
            self.db = parent.db
        else:
            # Fallback: create new connection
            self.db = Database(host="localhost", user="root", password="", database="coffeeshopsystem_db")
            self.db.connect()

        self._setup_ui()

    def _setup_ui(self):
        app_font = QFont(APP_FONT_FAMILY, 10)
        self.setFont(app_font)

        main = QHBoxLayout(self)
        main.setContentsMargins(0, 0, 0, 0)
        main.setSpacing(0)

        # LEFT Panel logo & icons
        rail = QFrame()
        rail.setFixedWidth(90)
        rail.setStyleSheet(f"background: {COLORS['warm_beige']};")
        rail_layout = QVBoxLayout(rail)
        rail_layout.setContentsMargins(15, 15, 15, 15)
        rail_layout.setSpacing(100)

        # LOGO
        logo = QLabel()
        logo.setAlignment(Qt.AlignCenter)
        if os.path.exists(self._logo_path):
            logo.setPixmap(rounded_pixmap(self._logo_path, QSize(90, 56), radius=20))
        else:
            logo.setText("MK")
            logo.setStyleSheet(f"font-weight: 700; font-size: 20px; color: {COLORS['dark_brown']};")
        rail_layout.addWidget(logo)

        rail_layout.addStretch()

        # ===== MODIFIED: Navigation icons with HOME functionality =====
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

            elif tooltip == "Sales":
                btn.clicked.connect(self.go_to_sales)

            elif tooltip == "Stocks":
                btn.clicked.connect(self.go_to_stocks)

            if tooltip == "Menu":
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

        # CENTER CONTENT
        content_frame = QFrame()
        content_frame.setStyleSheet(f"background: {COLORS['white']};")
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(28, 20, 20, 20)
        content_layout.setSpacing(5)

        header_row = QHBoxLayout()
        header_title = QLabel("Checkout")
        header_title.setFont(QFont(APP_FONT_FAMILY, 24, QFont.Bold))
        header_title.setStyleSheet(f"color: {COLORS['dark_brown']};")
        header_row.addWidget(header_title)
        header_row.addStretch()

        # CATEGORY BUTTONS
        cat_layout = QHBoxLayout()
        cat_layout.setSpacing(14)
        self.category_buttons = []
        for category in ["Caffeine", "Beverages", "Pastries"]:
            btn = QPushButton(category)
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked=False, c=category: self.load_products(c))
            btn.setProperty("category", category)
            btn.setStyleSheet("""
                QPushButton {
                    background: white;
                    border-radius: 15px;
                    padding: 8px 20px;
                    border: 1px solid #ccbba0;
                }
                QPushButton:hover { background: #e4d4bd; }
            """)
            self.category_buttons.append(btn)
            cat_layout.addWidget(btn)
        content_layout.addLayout(cat_layout)

        # PRODUCT GRID
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background: {COLORS['white']};
            }}
        """)
        self.grid_container = QWidget()
        self.grid_container.setStyleSheet(f"background: {COLORS['white']};")
        self.grid = QGridLayout(self.grid_container)
        self.grid.setSpacing(5)
        self.grid.setContentsMargins(5, 5, 5, 5)
        self.scroll.setWidget(self.grid_container)
        content_layout.addWidget(self.scroll)

        # RIGHT PANEL: CART
        right = QFrame()
        right.setFixedWidth(400)
        right.setStyleSheet(f"background: {COLORS['light_bg']};")
        right_layout = QVBoxLayout(right)
        right_layout.setContentsMargins(10, 10, 10, 10)
        right_layout.setSpacing(20)

        summary_title = QLabel("Orders")
        summary_title.setFont(QFont(APP_FONT_FAMILY, 16, QFont.Bold))
        summary_title.setStyleSheet(f"color: {COLORS['dark_brown']};")

        right_layout.addWidget(summary_title)

        self.cart_list = QListWidget()
        self.cart_list.setMinimumHeight(300)
        self.cart_list.setStyleSheet(f"""
            QListWidget {{
                background: {COLORS['white']};
                border: 1px solid #d9cdbf;
                border-radius: 10px;
                padding: 10px;
                font-family: {APP_FONT_FAMILY};
            }}
        """)
        right_layout.addWidget(self.cart_list)

        self.subtotal_label = QLabel("₱ 0.00")
        self.subtotal_label.setStyleSheet(f"font-family: {APP_FONT_FAMILY}; font-size: 15px;")
        self.total_label = QLabel("₱ 0.00")
        self.total_label.setStyleSheet(f"font-family: {APP_FONT_FAMILY}; font-size: 15px; font-weight: bold;")

        row_sub = QHBoxLayout()
        sub_lbl = QLabel("Sub Total")
        sub_lbl.setStyleSheet(f"font-family: {APP_FONT_FAMILY}; font-size: 15px;")
        row_sub.addWidget(sub_lbl)
        row_sub.addStretch()
        row_sub.addWidget(self.subtotal_label)
        right_layout.addLayout(row_sub)

        discount_row = QHBoxLayout()
        discount_lbl = QLabel("Discount %")
        discount_lbl.setStyleSheet(f"font-family: {APP_FONT_FAMILY}; font-size: 15px;")
        self.discount_spin = QSpinBox()
        self.discount_spin.setRange(0, 100)
        self.discount_spin.setValue(3)
        self.discount_spin.setFixedWidth(60)
        self.discount_spin.setStyleSheet(f"""
            QSpinBox {{
                background: {COLORS['white']};
                border: 1px solid #d9cdbf;
                border-radius: 6px;
                padding: 4px 8px;
                font-family: {APP_FONT_FAMILY};
            }}
        """)
        self.discount_spin.valueChanged.connect(self.refresh_cart)
        discount_row.addWidget(discount_lbl)
        discount_row.addStretch()
        discount_row.addWidget(self.discount_spin)
        right_layout.addLayout(discount_row)

        row_tot = QHBoxLayout()
        tot_lbl = QLabel("Total")
        tot_lbl.setFont(QFont(APP_FONT_FAMILY, 15, QFont.Bold))
        tot_lbl.setStyleSheet(f"color: {COLORS['dark_brown']};")
        row_tot.addWidget(tot_lbl)
        row_tot.addStretch()
        self.total_label.setFont(QFont(APP_FONT_FAMILY, 15, QFont.Bold))
        self.total_label.setStyleSheet(f"color: {COLORS['dark_brown']};")
        row_tot.addWidget(self.total_label)
        right_layout.addLayout(row_tot)
        right_layout.addSpacing(10)

        # Action buttons
        btn_remove = QPushButton("Remove Selected")
        btn_remove.clicked.connect(self.remove_selected_item)
        btn_remove.setFixedHeight(45)
        btn_remove.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['white']};
                color: {COLORS['dark_brown']};
                padding: 10px;
                border-radius: 10px;
                border: 2px solid {COLORS['warm_beige']};
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background: {COLORS['light_bg']};
            }}
        """)

        btn_cancel = QPushButton("Clear Cart")
        btn_cancel.clicked.connect(self.cancel_order)
        btn_cancel.setFixedHeight(45)
        btn_cancel.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['white']};
                color: {COLORS['dark_brown']};
                padding: 10px;
                border-radius: 10px;
                border: 2px solid {COLORS['warm_beige']};
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background: {COLORS['light_bg']};
            }}
        """)

        btn_pay = QPushButton("Pay")
        btn_pay.setCursor(Qt.PointingHandCursor)
        btn_pay.setFixedHeight(50)
        btn_pay.clicked.connect(self.process_payment)
        btn_pay.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['accent_green']};
                color: {COLORS['white']};
                padding: 12px;
                border-radius: 10px;
                font-family: {APP_FONT_FAMILY};
                font-size: 14px;
                font-weight: 600;
                border: none;
            }}
            QPushButton:hover {{
                background: #2d6b30;
            }}
        """)

        right_layout.addWidget(btn_remove)
        right_layout.addWidget(btn_cancel)
        right_layout.addStretch()
        right_layout.addWidget(btn_pay)

        main.addWidget(rail)
        main.addWidget(content_frame, 1)
        main.addWidget(right)

        self.load_products(self._current_category)

    # ===== NEW: HOME NAVIGATION METHOD =====
    def confirm_home_action(self):
        """Show confirmation dialog for Home button"""
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("Logout Confirmation")
        msg_box.setText("Do you want to stay logged in or logout?")
        msg_box.setIcon(QMessageBox.Question)

        # Create custom buttons
        stay_btn = msg_box.addButton("Stay Logged In", QMessageBox.AcceptRole)
        logout_btn = msg_box.addButton("Logout", QMessageBox.RejectRole)

        # Style the message box
        msg_box.setStyleSheet(f"""
            QMessageBox {{
                background: {COLORS['white']};
            }}
            QLabel {{
                color: {COLORS['dark_brown']};
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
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
            QPushButton:hover {{
                background: #5a4233;
            }}
        """)
        msg_box.exec()

        # Check which button was clicked
        if msg_box.clickedButton() == logout_btn:
            if self.main_window:
                # Clear cart if in OrderWindow
                if hasattr(self, 'cart'):
                    self.cart.clear()
                    self.refresh_cart()

                # Go to welcome screen first
                self.main_window.show_welcome()

                # Then show login dialog
                self.main_window.show_login()


    def go_to_home(self):
        """Navigate back to welcome screen"""
        if self.main_window:
            self.main_window.show_welcome()

    def go_to_stocks(self):
        if self.main_window:
            self.main_window.show_stocks(self.cashier_name)

    # Sales Nav
    def go_to_sales(self):
        """Navigate to sales window"""
        if self.main_window:
            if hasattr(self.main_window, 'sales_window'):
                self.main_window.sales_window.refresh_sales_data()
            self.main_window.show_sales(self.cashier_name)

    def load_products(self, category):
        """Load products from DATABASE for menu ordering"""
        self._current_category = category

        # Clear grid
        for i in reversed(range(self.grid.count())):
            item = self.grid.itemAt(i)
            widget = item.widget()
            if widget:
                widget.setParent(None)

        # Get products from database
        products = self.db.get_products_by_category(category)

        if not products:
            no_products_label = QLabel(f"No products in {category}")
            no_products_label.setAlignment(Qt.AlignCenter)
            no_products_label.setStyleSheet(f"""
                font-family: {APP_FONT_FAMILY};
                font-size: 14px;
                color: #999;
            """)
            self.grid.addWidget(no_products_label, 0, 0)
            return

        # Display products
        row, col = 0, 0
        cols = 3
        for product in products:
            # Construct image path
            img_path = os.path.join(ASSET_ROOT, product["img"]) if product.get("img") else None

            card = CoffeeCard(
                img_path,
                product["name"],
                float(product["price"]),
                product["category"],
                self.add_to_cart
            )
            self.grid.addWidget(card, row, col)
            col += 1
            if col >= cols:
                col = 0
                row += 1

    def add_to_cart(self, name, price):
        if name in self.cart:
            self.cart[name]["qty"] += 1
        else:
            self.cart[name] = {"price": price, "qty": 1}
        self.refresh_cart()

    def refresh_cart(self):
        self.cart_list.clear()
        subtotal = 0
        for name, data in self.cart.items():
            total = data["price"] * data["qty"]
            subtotal += total
            item_text = f"{name:<30}     x{data['qty']:<10}  — ₱{total:>8.2f}"
            self.cart_list.addItem(item_text)

        self.subtotal_label.setText(f"₱ {subtotal:.2f}")
        discount = self.discount_spin.value()
        discounted_total = subtotal - (subtotal * (discount / 100))
        self.total_label.setText(f"₱ {discounted_total:.2f}")

    def remove_selected_item(self):
        selected = self.cart_list.currentItem()
        if not selected:
            return
        text = selected.text()
        name = text.split(" x")[0].rstrip()
        if name in self.cart:
            if self.cart[name]["qty"] > 1:
                self.cart[name]["qty"] -= 1
            else:
                del self.cart[name]
        self.refresh_cart()

    def cancel_order(self):
        self.cart.clear()
        self.refresh_cart()

    # ===== NEW: PAYMENT PROCESSING WITH DATABASE =====
    # def process_payment(self):
    #     """Process payment with complete error handling"""
    #     if not self.cart:
    #         QMessageBox.warning(self, "Empty Cart", "Please add items before checkout.")
    #         return
    #
    #     # Calculate totals
    #     subtotal = sum(float(data["price"]) * int(data["qty"]) for data in self.cart.values())
    #     discount = float(self.discount_spin.value())
    #     total = float(subtotal - (subtotal * discount / 100.0))
    #
    #     # Show payment confirmation dialog
    #     dialog = ConfirmCheckoutDialog(total, self)
    #     if dialog.exec() != QDialog.Accepted:
    #         return
    #
    #     try:
    #         # Check database connection
    #         if not self.db.connection or not self.db.connection.is_connected():
    #             QMessageBox.critical(
    #                 self,
    #                 "Database Error",
    #                 "Database connection lost. Please restart the application."
    #             )
    #             return
    #
    #         # Pre-check stock availability
    #         cursor = self.db.connection.cursor(dictionary=True)
    #         stock_issues = []
    #
    #         for product_name, item in self.cart.items():
    #             try:
    #                 cursor.execute(
    #                     "SELECT product_id, stock_quantity FROM products WHERE name = %s",
    #                     (product_name,)
    #                 )
    #                 result = cursor.fetchone()
    #
    #                 if not result:
    #                     stock_issues.append(f"❌ '{product_name}' not found")
    #                     continue
    #
    #                 # Handle NULL stock_quantity
    #                 available_stock = result.get('stock_quantity')
    #                 if available_stock is None:
    #                     available_stock = 0
    #                 else:
    #                     available_stock = int(available_stock)
    #
    #                 requested_qty = int(item["qty"])
    #
    #                 if available_stock < requested_qty:
    #                     stock_issues.append(
    #                         f"❌ '{product_name}': Need {requested_qty}, have {available_stock}"
    #                     )
    #
    #             except Exception as e:
    #                 print(f"❌ Error checking stock for {product_name}: {e}")
    #                 stock_issues.append(f"❌ '{product_name}': Error checking stock")
    #
    #         cursor.close()
    #
    #         # Show stock errors if any
    #         if stock_issues:
    #             error_msg = "Cannot complete checkout:\n\n"
    #             error_msg += "\n".join(stock_issues)
    #             error_msg += "\n\nPlease add stock in the Stocks menu."
    #
    #             QMessageBox.critical(self, "Insufficient Stock", error_msg)
    #             return
    #
    #         # Create order
    #         print(f"📄 Creating order with {len(self.cart)} items...")
    #
    #         order_id = self.db.create_order(
    #             cart=self.cart,
    #             discount=discount,
    #             cashier=self.cashier_name
    #         )
    #
    #         if not order_id:
    #             raise ValueError("Order creation failed - no order ID returned")
    #
    #         print(f"✅ Order #{order_id} created successfully")
    #
    #         # Create receipt
    #         receipt_id = self.db.create_receipt(
    #             order_id=order_id,
    #             amount_paid=float(dialog.amount_paid),
    #             payment_method="Cash",
    #             customer_name="Walk-in Customer"
    #         )
    #
    #         if not receipt_id:
    #             raise ValueError("Receipt creation failed")
    #
    #         # Update cashier in receipt
    #         cursor = self.db.connection.cursor()
    #         cursor.execute(
    #             "UPDATE receipts SET cashier = %s WHERE receipt_id = %s",
    #             (self.cashier_name, receipt_id)
    #         )
    #         self.db.connection.commit()
    #         cursor.close()
    #
    #         # Get and display receipt
    #         receipt_data = self.db.get_receipt_details(receipt_id)
    #
    #         if receipt_data:
    #             receipt_data['cashier_name'] = self.cashier_name
    #
    #             # Show receipt window
    #             receipt_win = ReceiptWindow(receipt_data, self)
    #             receipt_win.show()
    #
    #
    #             # Clear cart
    #             self.cart.clear()
    #             self.refresh_cart()
    #
    #             # Refresh sales window
    #             if self.main_window and hasattr(self.main_window, 'sales_window'):
    #                 self.main_window.sales_window.refresh_sales_data()
    #
    #             # Success message
    #             QMessageBox.information(
    #                 self,
    #                 "Success",
    #                 f"Order #{order_id} completed successfully!\n\nReceipt #{receipt_id} generated."
    #             )
    #         else:
    #             QMessageBox.warning(
    #                 self,
    #                 "Partial Success",
    #                 f"Order #{order_id} created but receipt could not be displayed."
    #             )
    #
    #     except ValueError as ve:
    #         # Validation errors
    #         error_msg = str(ve)
    #         if not error_msg or error_msg == "0":
    #             error_msg = "Order validation failed. Please check product stock levels."
    #
    #         QMessageBox.critical(self, "Checkout Error", error_msg)
    #         print(f"❌ Validation error: {ve}")
    #
    #     except Exception as e:
    #         # Database errors
    #         error_msg = str(e)
    #
    #         # Handle empty error message
    #         if not error_msg or error_msg == "0":
    #             error_msg = "An unknown database error occurred during checkout."
    #
    #         # Add context based on error
    #         if "connection" in error_msg.lower():
    #             error_msg += "\n\n💡 Database connection lost."
    #         elif "foreign key" in error_msg.lower():
    #             error_msg += "\n\n💡 Database relationship error."
    #         elif "column" in error_msg.lower():
    #             error_msg += "\n\n💡 Database schema mismatch."
    #
    #         QMessageBox.critical(self, "Database Error", f"Checkout failed:\n\n{error_msg}")
    #
    #         print(f"❌ Checkout error: {e}")
    #         import traceback
    #         traceback.print_exc()
    def process_payment(self):
        if not self.cart:
            QMessageBox.warning(self, "Empty Cart", "Please add items before checkout.")
            return

        # Calculate totals
        subtotal = sum(data["price"] * data["qty"] for data in self.cart.values())
        discount = self.discount_spin.value()
        total = subtotal - (subtotal * discount / 100.0)

        # Show payment confirmation dialog
        dialog = ConfirmCheckoutDialog(total, self)
        if dialog.exec() == QDialog.Accepted:
            try:
                # Create order - using explicit parameter names
                order_id = self.db.create_order(
                    self.cart,
                    discount,
                    self.cashier_name
                )

                # Create receipt
                receipt_id = self.db.create_receipt(
                    order_id=order_id,
                    amount_paid=dialog.amount_paid,
                    payment_method="Cash",
                    customer_name="Walk-in Customer"
                )

                if receipt_id:
                    # Update cashier in receipts
                    cursor = self.db.connection.cursor()
                    cursor.execute(
                        "UPDATE receipts SET cashier = %s WHERE receipt_id = %s",
                        (self.cashier_name, receipt_id)
                    )
                    self.db.connection.commit()
                    cursor.close()

                    # Get receipt details and display
                    receipt_data = self.db.get_receipt_details(receipt_id)

                    if receipt_data:
                        receipt_data['cashier_name'] = self.cashier_name
                        receipt_win = ReceiptWindow(receipt_data, self)
                        receipt_win.show()

                        # Clear cart
                        self.cart.clear()
                        self.refresh_cart()

                        if self.main_window and hasattr(self.main_window, 'sales_window'):
                            self.main_window.sales_window.refresh_sales_data()

                        # Create custom styled success message
                        msg = QMessageBox(self)
                        msg.setWindowTitle("Success")
                        msg.setText(f"Order #{order_id} completed!")
                        msg.setIcon(QMessageBox.Information)
                        msg.setStyleSheet(f"""
                            QMessageBox {{
                                background-color: {COLORS['white']};
                            }}
                            QLabel {{
                                color: {COLORS['dark_brown']};
                                font-family: {APP_FONT_FAMILY};
                                font-size: 14px;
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
                        msg.exec()

            except ValueError as ve:
                QMessageBox.critical(self, "Stock Error", str(ve))
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Checkout failed: {e}")
                print(f"Full error: {e}")
                import traceback
                traceback.print_exc()

# Checkout
class ConfirmCheckoutDialog(QDialog):
    def __init__(self, total_amount, parent=None):
        super().__init__(parent)
        self.total_amount = total_amount
        self.confirmed = False
        self.amount_paid = 0.0
        self.setWindowTitle("Confirm Checkout")
        self.setFixedSize(500, 400)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        container = QFrame()
        container.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['white']};
                border: 3px solid {COLORS['dark_brown']};
                border-radius: 5px;
            }}
        """)
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(25, 25, 25, 25)
        container_layout.setSpacing(12)

        # Title
        title = QLabel("Confirm Checkout")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont(APP_FONT_FAMILY, 20, QFont.Weight.Bold))
        title.setStyleSheet(f"""
            QLabel{{
                color: {COLORS['dark_brown']};
                border: none;
            }}
        """)
        container_layout.addWidget(title)

        # # Divider line
        # line1 = QFrame()
        # line1.setFrameShape(QFrame.HLine)
        # line1.setFixedHeight(20)
        # line1.setStyleSheet(f"background: {COLORS['warm_beige']};")
        # container_layout.addWidget(line1)

        # Total Amount
        total_label = QLabel(f"Total Amount: ₱{self.total_amount:.2f}")
        total_label.setAlignment(Qt.AlignCenter)
        total_label.setFont(QFont(APP_FONT_FAMILY, 18, QFont.Weight.Bold))
        total_label.setStyleSheet(f"""
            color: {COLORS['dark_brown']};
            background: {COLORS['light_bg']};
            padding: 12px;
            border-radius: 5px;
        """)
        container_layout.addWidget(total_label)

        # Payment Label - Fixed size issue
        payment_label = QLabel("Enter Payment Amount:")
        payment_label.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        payment_label.setStyleSheet(f"color: {COLORS['dark_brown']}; border: none;")
        container_layout.addWidget(payment_label)

        # Payment Input
        self.payment_input = QLineEdit()
        self.payment_input.setPlaceholderText(f"Minimum: ₱{self.total_amount:.2f}")
        self.payment_input.setText(f"{self.total_amount:.2f}")
        self.payment_input.setFixedHeight(50)
        self.payment_input.setAlignment(Qt.AlignCenter)
        self.payment_input.setStyleSheet(f"""
            QLineEdit {{
                background: {COLORS['white']};
                border: 2px solid {COLORS['warm_beige']};
                border-radius: 5px;
                padding: 8px 20px;
                font-family: {APP_FONT_FAMILY};
                font-size: 16px;
                font-weight: 600;
                color: {COLORS['dark_brown']};
            }}
            QLineEdit:focus {{
                border: 2px solid {COLORS['dark_brown']};
            }}
        """)
        container_layout.addWidget(self.payment_input)

        # Change Label
        self.change_label = QLabel("Change: ₱0.00")
        self.change_label.setAlignment(Qt.AlignCenter)
        self.change_label.setFont(QFont(APP_FONT_FAMILY, 14, QFont.Weight.Bold))
        self.change_label.setStyleSheet(f"""
            color: {COLORS['accent_green']};
            background: {COLORS['light_bg']};
            padding: 10px;
            border-radius: 8px;
        """)
        container_layout.addWidget(self.change_label)
        self.payment_input.textChanged.connect(self.calculate_change)

        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(25)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedHeight(40)
        cancel_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        cancel_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['warm_beige']};
                color: {COLORS['dark_brown']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 10px;
                padding: 8px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
            }}
        """)
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(cancel_btn)

        confirm_btn = QPushButton("Confirm Payment")
        confirm_btn.setFixedHeight(40)
        confirm_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        confirm_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 10px;
                padding: 8px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['accent_green']};
                border-color: {COLORS['accent_green']};
            }}
        """)
        confirm_btn.clicked.connect(self.confirm_checkout)
        btn_layout.addWidget(confirm_btn)

        container_layout.addLayout(btn_layout)
        layout.addWidget(container)

    def calculate_change(self):
        try:
            paid = float(self.payment_input.text())
            change = paid - self.total_amount
            if change >= 0:
                self.change_label.setText(f"Change: ₱{change:.2f}")
                self.change_label.setStyleSheet(f"""
                    color: {COLORS['accent_green']};
                    background: {COLORS['light_bg']};
                    padding: 10px;
                    border-radius: 8px;
                    font-weight: bold;
                """)
            else:
                self.change_label.setText(f"Insufficient: ₱{abs(change):.2f} more needed")
                self.change_label.setStyleSheet(f"""
                    color: {COLORS['accent_red']};
                    background: {COLORS['light_bg']};
                    padding: 10px;
                    border-radius: 8px;
                    font-weight: bold;
                """)
        except ValueError:
            self.change_label.setText("Change: ₱0.00")
            self.change_label.setStyleSheet(f"""
                color: {COLORS['accent_green']};
                background: {COLORS['light_bg']};
                padding: 10px;
                border-radius: 8px;
                font-weight: bold;
            """)

    def confirm_checkout(self):
        try:
            paid = float(self.payment_input.text())
            if paid < self.total_amount:
                show_message().warning(self, "Insufficient Payment", "Payment amount is less than total.")
                return
            self.amount_paid = paid
            self.confirmed = True
            self.accept()
        except ValueError:
            show_message().warning(self, "Invalid Input", "Please enter a valid payment amount.")


# Receipt
class ReceiptWindow(QDialog):
    def __init__(self, receipt_data, parent=None):
        super().__init__(parent)
        self.receipt_data = receipt_data
        self.setWindowTitle("Receipt")
        self.setFixedSize(550,650)

        # Set white background for entire dialog
        self.setStyleSheet(f"""
            QDialog {{
                background: {COLORS['white']};
            }}
        """)
        # Center the window on screen
        self.center_on_screen()
        self._setup_ui()

    def center_on_screen(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)

    def _setup_ui(self):
        # MAIN LAYOUT - No frames, just white background
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(0)

        # No container frame - direct content layout
        container_layout = QVBoxLayout()
        container_layout.setContentsMargins(5, 5, 5, 5)
        container_layout.setSpacing(0)

        # SCROLLABLE CONTENT AREA
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background: {COLORS['white']};
            }}
            QScrollBar:vertical {{
                background: {COLORS['light_bg']};
                width: 10px;
                border-radius: 5px;
                margin: 0px;
            }}
            QScrollBar::handle:vertical {{
                background: {COLORS['warm_beige']};
                border-radius: 5px;
                min-height: 30px;
            }}
            QScrollBar::handle:vertical:hover {{
                background: {COLORS['dark_brown']};
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{
                background: none;
            }}
        """)
        # CONTENT WIDGET
        scroll_widget = QWidget()
        scroll_widget.setStyleSheet(f"background: {COLORS['white']};")
        scroll_layout = QVBoxLayout(scroll_widget)
        scroll_layout.setContentsMargins(5, 5, 5, 5)
        scroll_layout.setSpacing(20)

        # ========== HEADER SECTION ==========
        header_container = QWidget()
        header_container.setStyleSheet(f"background: {COLORS['white']}; border: none;")
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(8)

        # Logo/Title
        title = QLabel("MAISON KOFI")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont(APP_FONT_FAMILY, 28, QFont.Weight.Bold))
        title.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent;")
        header_layout.addWidget(title)

        # Tagline
        tagline = QLabel("Coffee Shop System")
        tagline.setAlignment(Qt.AlignCenter)
        tagline.setFont(QFont(APP_FONT_FAMILY, 12))
        tagline.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent;")
        header_layout.addWidget(tagline)

        scroll_layout.addWidget(header_container)

        # Divider
        self.add_divider(scroll_layout)

        # ========== RECEIPT INFO SECTION ==========
        info_frame = QFrame()
        info_frame.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['light_bg']};
                border-radius: 8px;
                padding: 5px;
            }}
        """)
        info_layout = QVBoxLayout(info_frame)
        info_layout.setContentsMargins(10, 10, 10, 10)
        info_layout.setSpacing(0)

        # Receipt details with better formatting
        receipt_info = [
            ("Receipt #:", self.receipt_data['receipt_number']),
            ("Date:", self.receipt_data['receipt_date'].strftime('%m/%d/%Y %I:%M %p')),
            ("Order #:", str(self.receipt_data['order_id'])),
            ("Customer:", self.receipt_data['customer_name']),
            ("Cashier:", self.receipt_data.get('cashier_name', 'N/A'))
        ]
        for label_text, value_text in receipt_info:
            row = self.create_info_row(label_text, value_text)
            info_layout.addWidget(row)

        scroll_layout.addWidget(info_frame)

        # ========== ITEMS SECTION ==========
        scroll_layout.addSpacing(5)

        items_header = QLabel("ITEMS")
        items_header.setFont(QFont(APP_FONT_FAMILY, 14, QFont.Weight.Bold))
        items_header.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; padding: 10px 0 10px 0;")
        scroll_layout.addWidget(items_header)

        self.add_divider(scroll_layout, light=False)

        scroll_layout.addSpacing(5)

        # Items list
        for item in self.receipt_data['items']:
            item_widget = self.create_item_widget(item)
            scroll_layout.addWidget(item_widget)

        scroll_layout.addSpacing(5)

        # ========== TOTALS SECTION ==========
        self.add_divider(scroll_layout, light=False)
        scroll_layout.addSpacing(5)

        totals_frame = QFrame()
        totals_frame.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['light_bg']};
                border-radius: 10px;
                padding: 10px;
            }}
        """)
        totals_layout = QVBoxLayout(totals_frame)
        totals_layout.setContentsMargins(15, 15, 15, 15)
        totals_layout.setSpacing(5)

        # Calculate values
        subtotal = float(self.receipt_data['subtotal'])
        discount = float(self.receipt_data['discount_percent'])
        discount_amount = subtotal * discount / 100
        total = float(self.receipt_data['total_amount'])
        paid = float(self.receipt_data['amount_paid'])
        change = float(self.receipt_data['change_amount'])

        # Subtotal
        totals_layout.addWidget(self.create_total_row("Subtotal:", f"₱{subtotal:.2f}", bold=False))

        # Discount
        if discount > 0:
            totals_layout.addWidget(
                self.create_total_row(f"Discount ({discount:.0f}%):", f"-₱{discount_amount:.2f}",
                                      bold=False, color=COLORS['accent_red'])
            )

        # Separator line
        separator = QFrame()
        separator.setFrameShape(QFrame.HLine)
        separator.setFixedHeight(1)
        separator.setStyleSheet(f"background: {COLORS['black']}; border: none; margin: 8px 0;")
        totals_layout.addWidget(separator)

        # TOTAL (highlighted)
        total_row = self.create_total_row("TOTAL:", f"₱{total:.2f}", bold=True, size=16)
        totals_layout.addWidget(total_row)

        # Separator
        totals_layout.addSpacing(8)
        separator2 = QFrame()
        separator2.setFrameShape(QFrame.HLine)
        separator2.setFixedHeight(1)
        separator2.setStyleSheet(f"background: {COLORS['black']}; border: none; margin: 8px 0;")
        totals_layout.addWidget(separator2)
        totals_layout.addSpacing(8)

        # Payment details
        totals_layout.addWidget(self.create_total_row("Amount Paid:", f"₱{paid:.2f}", bold=False))
        totals_layout.addWidget(self.create_total_row("Change:", f"₱{change:.2f}",
                                                      bold=True, color=COLORS['accent_green']))
        scroll_layout.addWidget(totals_frame)

        # ========== FOOTER ==========
        scroll_layout.addSpacing(15)

        footer = QLabel("Thank you for your purchase!")
        footer.setAlignment(Qt.AlignCenter)
        footer.setFont(QFont(APP_FONT_FAMILY, 14, QFont.Weight.Bold))
        footer.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; padding: 15px;")
        scroll_layout.addWidget(footer)

        scroll_layout.addStretch()

        # Set scroll widget
        scroll_area.setWidget(scroll_widget)
        container_layout.addWidget(scroll_area)

        main_layout.addLayout(container_layout)

        # ========== BUTTONS ==========
        btn_container = QWidget()
        btn_container.setStyleSheet(f"background: {COLORS['white']};")
        btn_layout = QHBoxLayout(btn_container)
        btn_layout.setContentsMargins(0, 0, 0, 0)
        btn_layout.setSpacing(10)

        # Print button
        print_btn = QPushButton("Print Receipt")
        print_btn.setFixedHeight(50)
        print_btn.setCursor(Qt.PointingHandCursor)
        print_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        print_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: none;
                border-radius: 12px;
                padding: 12px 20px;
            }}
            QPushButton:hover {{
                background: #5a4233;
            }}
        """)
        print_btn.clicked.connect(self.print_receipt)
        btn_layout.addWidget(print_btn)

        # Close button
        close_btn = QPushButton("Close")
        close_btn.setFixedHeight(50)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        close_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['warm_beige']};
                color: {COLORS['dark_brown']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 12px;
                padding: 12px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
            }}
        """)
        close_btn.clicked.connect(self.close)
        btn_layout.addWidget(close_btn)

        main_layout.addWidget(btn_container)

    # HELPER METHODS FOR CONSISTENT FORMATTING
    def add_divider(self, layout, light=False):
        """Add a horizontal divider line"""
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFixedHeight(1)
        color = COLORS['warm_beige'] if light else COLORS['dark_brown']
        line.setStyleSheet(f"background: {color}; border: none; margin: 10px 0;")
        layout.addWidget(line)

    def create_info_row(self, label_text, value_text):
        """Create a formatted info row with label and value"""
        row = QWidget()
        row.setStyleSheet("background: transparent;")
        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(0, 0, 0, 0)
        row_layout.setSpacing(10)

        label = QLabel(label_text)
        label.setFont(QFont(APP_FONT_FAMILY, 11, QFont.Weight.Bold))
        label.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent;")
        label.setFixedWidth(100)
        row_layout.addWidget(label)

        value = QLabel(str(value_text))
        value.setFont(QFont(APP_FONT_FAMILY, 11))
        value.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent;")
        value.setWordWrap(True)
        row_layout.addWidget(value, 1)

        return row

    def create_item_widget(self, item):
        """Create a formatted item widget"""
        item_frame = QFrame()
        item_frame.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['white']};
                border: 1px solid {COLORS['black']};
                border-radius: 8px;
                padding: 12px;
            }}
        """)
        item_layout = QVBoxLayout(item_frame)
        item_layout.setContentsMargins(12, 12, 12, 12)
        item_layout.setSpacing(8)

        # Item name
        name = QLabel(item['name'])
        name.setFont(QFont(APP_FONT_FAMILY, 12, QFont.Weight.Bold))
        name.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent;")
        name.setWordWrap(True)
        item_layout.addWidget(name)

        # Quantity and price row
        detail_row = QWidget()
        detail_row.setStyleSheet("background: transparent;")
        detail_layout = QHBoxLayout(detail_row)
        detail_layout.setContentsMargins(0, 0, 0, 0)
        detail_layout.setSpacing(10)

        qty_price = QLabel(f"{item['quantity']} × ₱{float(item['unit_price']):.2f}")
        qty_price.setFont(QFont(APP_FONT_FAMILY, 11))
        qty_price.setStyleSheet("color: #666; background: transparent;")
        detail_layout.addWidget(qty_price)

        detail_layout.addStretch()

        total = QLabel(f"₱{float(item['total']):.2f}")
        total.setFont(QFont(APP_FONT_FAMILY, 11, QFont.Weight.Bold))
        total.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent;")
        detail_layout.addWidget(total)

        item_layout.addWidget(detail_row)

        return item_frame

    def create_total_row(self, label_text, value_text, bold=False, size=12, color=None):
        """Create a formatted total row"""
        row = QWidget()
        row.setStyleSheet("background: transparent;")
        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(0, 0, 0, 0)
        row_layout.setSpacing(10)

        weight = QFont.Weight.Bold if bold else QFont.Weight.Normal

        label = QLabel(label_text)
        label.setFont(QFont(APP_FONT_FAMILY, size, weight))
        label_color = color if color else COLORS['dark_brown']
        label.setStyleSheet(f"color: {label_color}; background: transparent;")
        row_layout.addWidget(label)

        row_layout.addStretch()

        value = QLabel(value_text)
        value.setFont(QFont(APP_FONT_FAMILY, size, weight))
        value_color = color if color else COLORS['dark_brown']
        value.setStyleSheet(f"color: {value_color}; background: transparent;")
        row_layout.addWidget(value)
        return row

    def print_receipt(self):
        """Save receipt to text file"""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Receipt",
            f"Receipt_{self.receipt_data['receipt_number']}.txt",
            "Text Files (*.txt)"
        )

        if not file_path:
            return

        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write("=" * 50 + "\n")
                f.write("        MAISON KOFI\n")
                f.write("     Coffee Shop System\n")
                f.write("=" * 50 + "\n\n")
                f.write(f"Receipt #: {self.receipt_data['receipt_number']}\n")
                f.write(f"Date: {self.receipt_data['receipt_date'].strftime('%m/%d/%Y %I:%M %p')}\n")
                f.write(f"Order #: {self.receipt_data['order_id']}\n")
                f.write(f"Customer: {self.receipt_data['customer_name']}\n")
                f.write(f"Cashier: {self.receipt_data.get('cashier_name', 'N/A')}\n")
                f.write("\n" + "-" * 50 + "\n")
                f.write("ITEMS:\n")
                f.write("-" * 50 + "\n")

                for item in self.receipt_data['items']:
                    f.write(f"\n{item['name']}\n")
                    f.write(f"  {item['quantity']} x ₱{float(item['unit_price']):.2f} = ₱{float(item['total']):.2f}\n")

                f.write("\n" + "-" * 50 + "\n")
                f.write(f"Subtotal: ₱{float(self.receipt_data['subtotal']):.2f}\n")

                discount = float(self.receipt_data['discount_percent'])
                if discount > 0:
                    discount_amt = float(self.receipt_data['subtotal']) * discount / 100
                    f.write(f"Discount ({discount:.0f}%): -₱{discount_amt:.2f}\n")

                f.write(f"\nTOTAL: ₱{float(self.receipt_data['total_amount']):.2f}\n")
                f.write(f"\nAmount Paid: ₱{float(self.receipt_data['amount_paid']):.2f}\n")
                f.write(f"Change: ₱{float(self.receipt_data['change_amount']):.2f}\n")
                f.write("\n" + "=" * 50 + "\n")
                f.write("   Thank you for your purchase!\n")
                f.write("=" * 50 + "\n")

            show_message(self, "Success", f"Receipt saved to:\n{file_path}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save receipt:\n{str(e)}")


# Helper function for styled message boxes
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