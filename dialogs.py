import os
import datetime
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QFrame, QSpinBox, QMessageBox, QScrollArea,
    QFileDialog, QApplication, QWidget
)
from constants import COLORS, APP_FONT_FAMILY
from utils import show_message

# Payment confirmation dialog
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
        title.setStyleSheet(f"color: {COLORS['dark_brown']}; border: none;")
        container_layout.addWidget(title)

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

        # Payment Label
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
                QMessageBox.warning(self, "Insufficient Payment", "Payment amount is less than total.")
                return
            self.amount_paid = paid
            self.confirmed = True
            self.accept()
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Please enter a valid payment amount.")

# Receipt display and print dialog
class ReceiptWindow(QDialog):
    def __init__(self, receipt_data, parent=None):
        super().__init__(parent)
        self.receipt_data = receipt_data
        self.setWindowTitle("Receipt")
        self.setFixedSize(500, 600)
        self.center_on_screen()
        self._setup_ui()

    def center_on_screen(self):
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(10)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFixedHeight(530)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setStyleSheet(f"""
            QScrollArea {{ border: none; background: transparent; }}
            QScrollBar:vertical {{
                background: {COLORS['light_bg']};
                width: 12px;
                border-radius: 6px;
            }}
            QScrollBar::handle:vertical {{
                background: {COLORS['dark_brown']};
                border-radius: 6px;
                min-height: 20px;
            }}
            QScrollBar::handle:vertical:hover {{ background: #5a4233; }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0px; }}
        """)

        scroll_widget = QWidget()
        scroll_widget.setStyleSheet("background: transparent;")
        scroll_layout = QVBoxLayout(scroll_widget)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_layout.setSpacing(0)

        # Main receipt frame
        receipt_frame = QFrame()
        receipt_frame.setStyleSheet(f"QFrame {{ background: {COLORS['white']}; border: none; }}")
        receipt_layout = QVBoxLayout(receipt_frame)
        receipt_layout.setContentsMargins(0, 0, 0, 0)
        receipt_layout.setSpacing(12)

        # Header
        header = QLabel("MAISON KOFI")
        header.setAlignment(Qt.AlignCenter)
        header.setFont(QFont(APP_FONT_FAMILY, 22, QFont.Weight.Bold))
        header.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; border: none;")
        receipt_layout.addWidget(header)

        tagline = QLabel("Coffee Shop System")
        tagline.setAlignment(Qt.AlignCenter)
        tagline.setFont(QFont(APP_FONT_FAMILY, 11))
        tagline.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; border: none;")
        receipt_layout.addWidget(tagline)

        # Divider
        line1 = QFrame()
        line1.setFrameShape(QFrame.HLine)
        line1.setFixedHeight(1)
        line1.setStyleSheet(f"background: {COLORS['dark_brown']}; border: none;")
        receipt_layout.addWidget(line1)

        # Receipt info
        info_box = QFrame()
        info_box.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['white']};
                border-radius: 10px;
                padding: 12px;
            }}
        """)
        info_layout = QVBoxLayout(info_box)
        info_layout.setSpacing(5)
        info_layout.setContentsMargins(10, 10, 10, 10)

        info_text = f"""
        <p style="margin: 4px 0; line-height: 1.6;">
        <b>Receipt #:</b> {self.receipt_data['receipt_number']}<br>
        <b>Date:</b> {self.receipt_data['receipt_date'].strftime('%m/%d/%Y %I:%M %p')}<br>
        <b>Order #:</b> {self.receipt_data['order_id']}<br>
        <b>Customer:</b> {self.receipt_data['customer_name']}<br>
        <b>Cashier:</b> {self.receipt_data.get('cashier_name', 'N/A')}
        </p>
        """
        info_label = QLabel(info_text)
        info_label.setWordWrap(True)
        info_label.setStyleSheet(f"""
            font-family: {APP_FONT_FAMILY}; 
            font-size: 12px; 
            color: {COLORS['dark_brown']};
            background: transparent;
            border: none;
        """)
        info_layout.addWidget(info_label)
        receipt_layout.addWidget(info_box)

        # Items section
        line2 = QFrame()
        line2.setFrameShape(QFrame.HLine)
        line2.setFixedHeight(1)
        line2.setStyleSheet(f"background: {COLORS['dark_brown']}; border: none;")
        receipt_layout.addWidget(line2)

        items_label = QLabel("<b>ITEMS:</b>")
        items_label.setStyleSheet(f"""
            font-family: {APP_FONT_FAMILY}; 
            font-size: 13px; 
            color: {COLORS['dark_brown']};
            background: transparent;
            border: none;
            padding: 5px 0;
        """)
        receipt_layout.addWidget(items_label)

        # Items list
        for item in self.receipt_data['items']:
            item_frame = QFrame()
            item_frame.setStyleSheet(f"""
                QFrame {{
                    background: {COLORS['light_bg']};
                    border-radius: 8px;
                    padding: 10px;
                }}
            """)
            item_layout = QVBoxLayout(item_frame)
            item_layout.setSpacing(4)
            item_layout.setContentsMargins(10, 8, 10, 8)

            item_name = QLabel(f"<b>{item['name']}</b>")
            item_name.setStyleSheet(f"""
                font-family: {APP_FONT_FAMILY}; 
                font-size: 12px; 
                color: {COLORS['dark_brown']};
                background: transparent;
            """)
            item_layout.addWidget(item_name)

            item_detail = QLabel(f"{item['quantity']} x ₱{float(item['unit_price']):.2f} = ₱{float(item['total']):.2f}")
            item_detail.setStyleSheet(f"""
                font-family: {APP_FONT_FAMILY}; 
                font-size: 11px; 
                color: #666;
                background: transparent;
            """)
            item_layout.addWidget(item_detail)

            receipt_layout.addWidget(item_frame)

        # Totals section
        line3 = QFrame()
        line3.setFrameShape(QFrame.HLine)
        line3.setFixedHeight(1)
        line3.setStyleSheet(f"background: {COLORS['dark_brown']}; border: none;")
        receipt_layout.addWidget(line3)

        subtotal = float(self.receipt_data['subtotal'])
        discount = float(self.receipt_data['discount_percent'])
        total = float(self.receipt_data['total_amount'])
        paid = float(self.receipt_data['amount_paid'])
        change = float(self.receipt_data['change_amount'])

        totals_box = QFrame()
        totals_box.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['light_bg']};
                border-radius: 10px;
                padding: 12px;
            }}
        """)
        totals_layout = QVBoxLayout(totals_box)
        totals_layout.setSpacing(5)
        totals_layout.setContentsMargins(12, 12, 12, 12)

        totals_text = f"""
        <p style="margin: 4px 0; line-height: 1.6;">
        <b>Subtotal:</b> ₱{subtotal:.2f}<br>
        <b>Discount ({discount:.0f}%):</b> -₱{(subtotal * discount / 100):.2f}<br>
        <span style="font-size: 15px;"><b>TOTAL:</b> <b>₱{total:.2f}</b></span><br>
        <br>
        <b>Amount Paid:</b> ₱{paid:.2f}<br>
        <b>Change:</b> ₱{change:.2f}
        </p>
        """
        totals_label = QLabel(totals_text)
        totals_label.setStyleSheet(f"""
            font-family: {APP_FONT_FAMILY}; 
            font-size: 12px; 
            color: {COLORS['dark_brown']};
            background: transparent;
            border: none;
        """)
        totals_layout.addWidget(totals_label)
        receipt_layout.addWidget(totals_box)

        # Footer
        line4 = QFrame()
        line4.setFrameShape(QFrame.HLine)
        line4.setFixedHeight(1)
        line4.setStyleSheet(f"background: {COLORS['light_bg']}; border: none;")
        receipt_layout.addWidget(line4)

        footer = QLabel("Thank you for your purchase!")
        footer.setAlignment(Qt.AlignCenter)
        footer.setFont(QFont(APP_FONT_FAMILY, 12, QFont.Weight.Bold))
        footer.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; border: none; padding: 5px;")
        receipt_layout.addWidget(footer)

        scroll_layout.addWidget(receipt_frame)
        scroll_area.setWidget(scroll_widget)
        main_layout.addWidget(scroll_area)

        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)
        btn_layout.setContentsMargins(0, 0, 0, 0)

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
            QPushButton:hover {{ background: #5a4233; }}
            QPushButton:pressed {{ background: #3a2819; }}
        """)
        print_btn.clicked.connect(self.print_receipt)
        btn_layout.addWidget(print_btn)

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

        receipt_layout.addLayout(btn_layout)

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
                f.write("=" * 40 + "\n")
                f.write("        MAISON KOFI\n")
                f.write("     Coffee Shop System\n")
                f.write("=" * 40 + "\n")
                f.write(f"Receipt #: {self.receipt_data['receipt_number']}\n")
                f.write(f"Date: {self.receipt_data['receipt_date'].strftime('%m/%d/%Y %I:%M %p')}\n")
                f.write(f"Order #: {self.receipt_data['order_id']}\n")
                f.write(f"Customer: {self.receipt_data['customer_name']}\n")
                f.write(f"Cashier: {self.receipt_data.get('cashier_name', 'N/A')}\n")
                f.write("\n" + "-" * 40 + "\n")
                f.write("ITEMS:\n")
                f.write("-" * 40 + "\n")
                for item in self.receipt_data['items']:
                    f.write(f"{item['name']}\n")
                    f.write(f"  {item['quantity']} x ₱{float(item['unit_price']):.2f} = ₱{float(item['total']):.2f}\n")
                f.write("\n" + "-" * 40 + "\n")
                f.write(f"Subtotal: ₱{float(self.receipt_data['subtotal']):.2f}\n")
                f.write(f"Discount ({float(self.receipt_data['discount_percent']):.0f}%): -₱{(float(self.receipt_data['subtotal']) * float(self.receipt_data['discount_percent']) / 100):.2f}\n")
                f.write(f"TOTAL: ₱{float(self.receipt_data['total_amount']):.2f}\n")
                f.write(f"\nAmount Paid: ₱{float(self.receipt_data['amount_paid']):.2f}\n")
                f.write(f"Change: ₱{float(self.receipt_data['change_amount']):.2f}\n")
                f.write("\n" + "=" * 40 + "\n")
                f.write("   Thank you for your purchase!\n")
                f.write("=" * 40 + "\n")
            show_message(self, "Success", f"Receipt saved to:\n{file_path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save receipt:\n{str(e)}")

# Adding stock quantity to a product
class AddStockDialog(QDialog):
    def __init__(self, product_name, current_stock, parent=None):
        super().__init__(parent)
        self.product_name = product_name
        self.current_stock = current_stock
        self.quantity_to_add = 0
        self.setWindowTitle("Add Stock")
        self.setFixedSize(500, 350)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['white']};
                border-radius: 15px;
            }}
        """)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(25)

        # Title
        title = QLabel("Add Stock Quantity")
        title.setFont(QFont(APP_FONT_FAMILY, 22, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; border: none;")
        layout.addWidget(title)

        # Product Name Display
        product_container = QFrame()
        product_container.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['warm_beige']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 12px;
                padding: 15px;
            }}
        """)
        product_layout = QVBoxLayout(product_container)
        product_layout.setContentsMargins(10, 10, 10, 10)

        product_label = QLabel(f"Product: {self.product_name}")
        product_label.setFont(QFont(APP_FONT_FAMILY, 14, QFont.Weight.Bold))
        product_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        product_label.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; border: none;")
        product_layout.addWidget(product_label)

        layout.addWidget(product_container)

        # Quantity Input Label
        quantity_label = QLabel("Quantity to Add:")
        quantity_label.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        quantity_label.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; border: none;")
        layout.addWidget(quantity_label)

        # Quantity SpinBox
        self.quantity_spinbox = QSpinBox()
        self.quantity_spinbox.setRange(1, 9999)
        self.quantity_spinbox.setValue(1)
        self.quantity_spinbox.setFixedHeight(50)
        self.quantity_spinbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.quantity_spinbox.setStyleSheet(f"""
            QSpinBox {{
                background: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 10px;
                padding: 10px 15px;
                font-family: {APP_FONT_FAMILY};
                font-size: 16px;
                font-weight: bold;
                color: {COLORS['dark_brown']};
            }}
            QSpinBox::up-button {{
                width: 30px;
                border-radius: 5px;
                background: {COLORS['dark_brown']};
            }}
            QSpinBox::down-button {{
                width: 30px;
                border-radius: 5px;
                background: {COLORS['dark_brown']};
            }}
            QSpinBox::up-button:hover, QSpinBox::down-button:hover {{
                background: #5a4233;
            }}
        """)
        layout.addWidget(self.quantity_spinbox)

        layout.addStretch()

        # Buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedHeight(50)
        cancel_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['warm_beige']};
                color: {COLORS['dark_brown']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 12px;
                padding: 10px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
            }}
        """)
        cancel_btn.clicked.connect(self.reject)

        add_btn = QPushButton("Add Stock")
        add_btn.setFixedHeight(50)
        add_btn.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Weight.Bold))
        add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        add_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 12px;
                padding: 10px 20px;
            }}
            QPushButton:hover {{
                background: {COLORS['accent_green']};
                border-color: {COLORS['accent_green']};
            }}
        """)
        add_btn.clicked.connect(self.confirm_add_stock)
        add_btn.setDefault(True)

        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(add_btn)
        layout.addLayout(btn_layout)

    def confirm_add_stock(self):
        """Confirm and save the quantity"""
        self.quantity_to_add = self.quantity_spinbox.value()
        show_message(
            self,
            "Stock Added",
            f"Successfully added {self.quantity_to_add} units to {self.product_name}!"
        )
        self.accept()