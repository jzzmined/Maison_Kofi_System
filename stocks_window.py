import os
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel,
    QPushButton, QLineEdit, QComboBox, QScrollArea,
    QGridLayout, QFileDialog, QMessageBox, QDialog, QSpinBox, QApplication
)
from mysql.connector import Error
from constants import COLORS, ASSET_ROOT, LOGO_FILE, APP_FONT_FAMILY
from utils import rounded_pixmap, show_message
from widgets import IconButton
from dialogs import AddStockDialog


class StocksWindow(QWidget):
    """Inventory management window"""
    def __init__(self, parent=None, cashier_name=None):
        super().__init__(parent)
        self.main_window = parent
        self.cashier_name = cashier_name
        self._logo_path = os.path.join(ASSET_ROOT, LOGO_FILE)
        self.current_category = "Caffeine"
        self.product_image_path = None

        if parent and hasattr(parent, 'db'):
            self.db = parent.db
        else:
            from CoffeeSys_Database import Database
            self.db = Database(host="localhost", user="root", password="", database="coffeeshopsystem_db")
            self.db.connect()

        self._setup_ui()
        self.load_products()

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
            elif tooltip == "Sales":
                btn.clicked.connect(self.go_to_sales)

            if tooltip == "Stocks":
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

        title_label = QLabel("Product Management")
        title_label.setFont(QFont(APP_FONT_FAMILY, 24, QFont.Bold))
        title_label.setStyleSheet(f"color: {COLORS['white']};")
        title_layout.addWidget(title_label)

        content_layout.addWidget(title_bar)

        # Filter Controls
        filter_container = self._create_filter_controls()
        content_layout.addWidget(filter_container)

        # Body: Product List + Add Product Form
        body_container = self._create_body()
        content_layout.addWidget(body_container)

        return content_frame

    def _create_filter_controls(self):
        """Create category filter and search bar"""
        filter_container = QWidget()
        filter_container.setStyleSheet(f"background: {COLORS['light_bg']};")
        filter_layout = QHBoxLayout(filter_container)
        filter_layout.setContentsMargins(40, 25, 40, 20)
        filter_layout.setSpacing(15)

        # Category buttons
        self.category_buttons = []
        for category in ["Caffeine", "Beverages", "Pastries"]:
            btn = QPushButton(category)
            btn.setFixedHeight(45)
            btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked=False, c=category: self.filter_category(c))

            if category == self.current_category:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background: {COLORS['dark_brown']};
                        color: {COLORS['white']};
                        border: none;
                        border-radius: 12px;
                        padding: 10px 25px;
                        font-family: {APP_FONT_FAMILY};
                        font-size: 13px;
                        font-weight: 600;
                    }}
                    QPushButton:hover {{ background: #5a4233; }}
                """)
            else:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background: {COLORS['white']};
                        color: {COLORS['dark_brown']};
                        border: 2px solid {COLORS['warm_beige']};
                        border-radius: 12px;
                        padding: 10px 25px;
                        font-family: {APP_FONT_FAMILY};
                        font-size: 13px;
                        font-weight: 600;
                    }}
                    QPushButton:hover {{ border: 2px solid {COLORS['dark_brown']}; }}
                """)

            self.category_buttons.append(btn)
            filter_layout.addWidget(btn)

        filter_layout.addStretch()

        # Search Bar
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Search products...")
        self.search_bar.setFixedWidth(300)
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
            QLineEdit:focus {{ border: 2px solid {COLORS['dark_brown']}; }}
        """)
        self.search_bar.textChanged.connect(self.apply_search)
        filter_layout.addWidget(self.search_bar)

        search_btn = QPushButton("Search")
        search_btn.setFixedSize(100, 45)
        search_btn.setCursor(Qt.PointingHandCursor)
        search_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: none;
                border-radius: 12px;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
                font-weight: 600;
            }}
            QPushButton:hover {{ background: #5a4233; }}
        """)
        filter_layout.addWidget(search_btn)

        return filter_container

    def _create_body(self):
        """Create product list and add product form"""
        body_container = QWidget()
        body_container.setStyleSheet(f"background: {COLORS['light_bg']};")
        body_layout = QHBoxLayout(body_container)
        body_layout.setContentsMargins(40, 0, 40, 40)
        body_layout.setSpacing(30)

        # Left: Product List
        product_list_frame = self._create_product_list()
        body_layout.addWidget(product_list_frame, 2)

        # Right: Add Product Form
        add_product_frame = self._create_add_product_form()
        body_layout.addWidget(add_product_frame)

        return body_container

    def _create_product_list(self):
        """Create scrollable product grid"""
        product_list_frame = QFrame()
        product_list_frame.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['white']};
                border: 2px solid {COLORS['warm_beige']};
                border-radius: 15px;
            }}
        """)
        product_list_layout = QVBoxLayout(product_list_frame)
        product_list_layout.setContentsMargins(20, 20, 20, 20)
        product_list_layout.setSpacing(15)

        list_title = QLabel("Product List")
        list_title.setFont(QFont(APP_FONT_FAMILY, 18, QFont.Bold))
        list_title.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; border: none; padding: 0px;")
        product_list_layout.addWidget(list_title)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        scroll_widget = QWidget()
        scroll_widget.setStyleSheet(f"background: {COLORS['white']};")
        self.product_grid = QGridLayout(scroll_widget)
        self.product_grid.setSpacing(15)
        self.product_grid.setContentsMargins(5, 5, 5, 5)

        scroll_area.setWidget(scroll_widget)
        product_list_layout.addWidget(scroll_area)

        return product_list_frame

    def _create_add_product_form(self):
        """Create add product form"""
        add_product_frame = QFrame()
        add_product_frame.setFixedWidth(450)
        add_product_frame.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['warm_beige']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 15px;
            }}
        """)
        add_product_layout = QVBoxLayout(add_product_frame)
        add_product_layout.setContentsMargins(25, 25, 25, 25)
        add_product_layout.setSpacing(20)

        add_title = QLabel("Add Product")
        add_title.setFont(QFont(APP_FONT_FAMILY, 18, QFont.Bold))
        add_title.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; border: none; padding: 0px;")
        add_product_layout.addWidget(add_title)

        # Product Name
        name_label = QLabel("Product Name:")
        name_label.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Bold))
        name_label.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent; border: none; padding: 0px;")
        add_product_layout.addWidget(name_label)

        self.name_input = QLineEdit()
        self.name_input.setFixedHeight(45)
        self.name_input.setStyleSheet(f"""
            QLineEdit {{
                background: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 10px;
                padding: 10px 15px;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
        """)
        add_product_layout.addWidget(self.name_input)

        # Category
        category_label = QLabel("Category:")
        category_label.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Bold))
        category_label.setStyleSheet(
            f"color: {COLORS['dark_brown']}; background: transparent; border: none; padding: 0px;")
        add_product_layout.addWidget(category_label)

        self.category_input = QComboBox()
        self.category_input.addItems(["Caffeine", "Beverages", "Pastries"])
        self.category_input.setFixedHeight(45)
        self.category_input.setStyleSheet(f"""
            QComboBox {{
                background: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 10px;
                padding: 10px 15px;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
        """)
        add_product_layout.addWidget(self.category_input)

        # Price
        price_label = QLabel("Product Price:")
        price_label.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Bold))
        price_label.setStyleSheet(
            f"color: {COLORS['dark_brown']}; background: transparent; border: none; padding: 0px;")
        add_product_layout.addWidget(price_label)

        self.price_input = QLineEdit()
        self.price_input.setFixedHeight(45)
        self.price_input.setStyleSheet(f"""
            QLineEdit {{
                background: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 10px;
                padding: 10px 15px;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
            }}
        """)
        add_product_layout.addWidget(self.price_input)

        # Image
        image_label = QLabel("Product Image:")
        image_label.setFont(QFont(APP_FONT_FAMILY, 13, QFont.Bold))
        image_label.setStyleSheet(
            f"color: {COLORS['dark_brown']}; background: transparent; border: none; padding: 0px;")
        add_product_layout.addWidget(image_label)

        image_row = QHBoxLayout()
        self.image_path_label = QLabel("No image selected")
        self.image_path_label.setStyleSheet(f"""
            QLabel {{
                background: {COLORS['white']};
                border: 2px solid {COLORS['dark_brown']};
                border-radius: 10px;
                padding: 10px 15px;
                font-family: {APP_FONT_FAMILY};
                font-size: 12px;
                color: #666;
            }}
        """)
        image_row.addWidget(self.image_path_label, 1)

        browse_btn = QPushButton("Browse")
        browse_btn.setFixedSize(60, 30)
        browse_btn.setCursor(Qt.PointingHandCursor)
        browse_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: none;
                border-radius: 10px;
                font-family: {APP_FONT_FAMILY};
                font-size: 13px;
                font-weight: 600;
            }}
            QPushButton:hover {{ background: #5a4233; }}
        """)
        browse_btn.clicked.connect(self.browse_image)
        image_row.addWidget(browse_btn)

        add_product_layout.addLayout(image_row)
        add_product_layout.addStretch()

        # Add Product Button
        self.add_product_btn = QPushButton("Add Product")
        self.add_product_btn.setFixedSize(200, 30)
        self.add_product_btn.setCursor(Qt.PointingHandCursor)
        self.add_product_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: none;
                border-radius: 12px;
                font-family: {APP_FONT_FAMILY};
                font-size: 15px;
                font-weight: 100;
            }}
            QPushButton:hover {{ background: #5a4233; }}
            QPushButton:pressed {{ background: #3a2819; }}
        """)
        self.add_product_btn.clicked.connect(self.add_product)

        btn_center = QHBoxLayout()
        btn_center.addStretch()
        btn_center.addWidget(self.add_product_btn)
        btn_center.addStretch()
        add_product_layout.addLayout(btn_center)

        return add_product_frame

    def create_product_card(self, product):
        """Create individual product card"""
        card = QFrame()
        card.setFixedSize(180, 260)
        card.setStyleSheet(f"""
            QFrame {{
                background: {COLORS['light_bg']};
                border: 2px solid {COLORS['warm_beige']};
                border-radius: 15px;
            }}
        """)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(10, 10, 10, 10)
        card_layout.setSpacing(8)

        # Product Image
        img_label = QLabel()
        img_label.setFixedSize(160, 120)
        img_label.setAlignment(Qt.AlignCenter)

        img_path = os.path.join(ASSET_ROOT, product["img"])
        if os.path.exists(img_path):
            pix = rounded_pixmap(img_path, QSize(160, 120), radius=12)
            img_label.setPixmap(pix)
        else:
            img_label.setStyleSheet(f"background: {COLORS['warm_beige']}; border-radius: 12px;")
            img_label.setText("No Image")

        card_layout.addWidget(img_label)

        # Product Name
        name_label = QLabel(product["name"])
        name_label.setAlignment(Qt.AlignCenter)
        name_label.setWordWrap(True)
        name_label.setFixedHeight(35)
        name_label.setStyleSheet(f"""
            font-family: {APP_FONT_FAMILY};
            font-size: 13px;
            font-weight: 600;
            color: {COLORS['dark_brown']};
        """)
        card_layout.addWidget(name_label)

        # Price
        price_label = QLabel(f"₱ {product['price']}")
        price_label.setAlignment(Qt.AlignCenter)
        price_label.setStyleSheet(f"""
            font-family: {APP_FONT_FAMILY};
            font-size: 12px;
            color: {COLORS['dark_brown']};
        """)
        card_layout.addWidget(price_label)

        # Add Stock Button
        stock_btn = QPushButton("(Add Stock)")
        stock_btn.setFixedHeight(35)
        stock_btn.setCursor(Qt.PointingHandCursor)
        stock_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: {COLORS['white']};
                border: none;
                border-radius: 10px;
                font-family: {APP_FONT_FAMILY};
                font-size: 11px;
                font-weight: 600;
            }}
            QPushButton:hover {{ background: #5a4233; }}
        """)
        stock_btn.clicked.connect(lambda: self.add_stock_dialog(product["name"]))
        card_layout.addWidget(stock_btn)

        return card

    def load_products(self):
        """Load products from database"""
        for i in reversed(range(self.product_grid.count())):
            widget = self.product_grid.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        products = self.db.get_products_by_category(self.current_category)

        if not products:
            no_products_label = QLabel("No products in this category")
            no_products_label.setAlignment(Qt.AlignCenter)
            no_products_label.setStyleSheet(
                f"font-family: {APP_FONT_FAMILY}; font-size: 14px; color: #999; padding: 40px;")
            self.product_grid.addWidget(no_products_label, 0, 0, 1, 3)
            return

        row, col = 0, 0
        cols = 3
        for product in products:
            card = self.create_product_card(product)
            self.product_grid.addWidget(card, row, col)
            col += 1
            if col >= cols:
                col = 0
                row += 1

    def filter_category(self, category):
        """Filter products by category"""
        self.current_category = category

        for btn in self.category_buttons:
            if btn.text() == category:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background: {COLORS['dark_brown']};
                        color: {COLORS['white']};
                        border: none;
                        border-radius: 12px;
                        padding: 10px 25px;
                        font-family: {APP_FONT_FAMILY};
                        font-size: 13px;
                        font-weight: 600;
                    }}
                    QPushButton:hover {{ background: #5a4233; }}
                """)
            else:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background: {COLORS['white']};
                        color: {COLORS['dark_brown']};
                        border: 2px solid {COLORS['warm_beige']};
                        border-radius: 12px;
                        padding: 10px 25px;
                        font-family: {APP_FONT_FAMILY};
                        font-size: 13px;
                        font-weight: 600;
                    }}
                    QPushButton:hover {{ border: 2px solid {COLORS['dark_brown']}; }}
                """)

        self.load_products()

    def apply_search(self):
        """Search products by name"""
        search_text = self.search_bar.text().strip()

        for i in reversed(range(self.product_grid.count())):
            widget = self.product_grid.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        if search_text:
            products = self.db.search_products(search_text, self.current_category)
        else:
            products = self.db.get_products_by_category(self.current_category)

        if not products:
            no_results_label = QLabel("No matching products found")
            no_results_label.setAlignment(Qt.AlignCenter)
            no_results_label.setStyleSheet(
                f"font-family: {APP_FONT_FAMILY}; font-size: 14px; color: #999; padding: 40px;")
            self.product_grid.addWidget(no_results_label, 0, 0, 1, 3)
            return

        row, col = 0, 0
        cols = 3
        for product in products:
            card = self.create_product_card(product)
            self.product_grid.addWidget(card, row, col)
            col += 1
            if col >= cols:
                col = 0
                row += 1

    def browse_image(self):
        """Open file dialog to select image"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Product Image",
            "",
            "Image Files (*.png *.jpg *.jpeg *.bmp)"
        )

        if file_path:
            self.product_image_path = file_path
            file_name = os.path.basename(file_path)
            self.image_path_label.setText(file_name)
            self.image_path_label.setStyleSheet(f"""
                QLabel {{
                    background: {COLORS['white']};
                    border: 2px solid {COLORS['dark_brown']};
                    border-radius: 10px;
                    padding: 10px 15px;
                    font-family: {APP_FONT_FAMILY};
                    font-size: 12px;
                    color: {COLORS['dark_brown']};
                }}
            """)

    def add_product(self):
        """Add new product to database"""
        name = self.name_input.text().strip()
        category = self.category_input.currentText()
        price_text = self.price_input.text().strip()

        if not name:
            QMessageBox.warning(self, "Input Error", "Please enter product name.")
            return

        if not price_text:
            QMessageBox.warning(self, "Input Error", "Please enter product price.")
            return

        try:
            price = float(price_text)
            if price <= 0:
                QMessageBox.warning(self, "Input Error", "Price must be greater than zero.")
                return
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Invalid price format.")
            return

        if not self.product_image_path:
            QMessageBox.warning(self, "Input Error", "Please select a product image.")
            return

        try:
            import shutil
            image_filename = os.path.basename(self.product_image_path)
            destination = os.path.join(ASSET_ROOT, image_filename)

            if not os.path.exists(destination):
                shutil.copy(self.product_image_path, destination)
                print(f"✅ Image copied to: {destination}")
            else:
                print(f"ℹ️ Image already exists: {destination}")

            product_id = self.db.add_product(
                name=name,
                category=category,
                price=price,
                image_filename=image_filename,
                stock_quantity=0
            )

            if product_id:
                from constants import PRODUCTS
                new_product = {
                    "name": name,
                    "price": price,
                    "img": image_filename,
                    "category": category
                }
                PRODUCTS.append(new_product)

                show_message(
                    self,
                    "Success",
                    f"Product '{name}' added successfully!\n\n"
                    f"Product ID: {product_id}\n"
                    f"Category: {category}\n"
                    f"Price: ₱{price:.2f}\n"
                    f"Image: {image_filename}"
                )

                print(f"✅ Product added: {name} (ID: {product_id})")

                self.name_input.clear()
                self.price_input.clear()
                self.product_image_path = None
                self.image_path_label.setText("No image selected")
                self.image_path_label.setStyleSheet(f"""
                    QLabel {{
                        background: {COLORS['white']};
                        border: 2px solid {COLORS['dark_brown']};
                        border-radius: 10px;
                        padding: 10px 15px;
                        font-family: {APP_FONT_FAMILY};
                        font-size: 12px;
                        color: #666;
                    }}
                """)

                if category == self.current_category:
                    self.load_products()
            else:
                QMessageBox.critical(self, "Database Error", "Failed to add product.")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to add product: {str(e)}")
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()

    def add_stock_dialog(self, product_name):
        """Show dialog to add stock"""
        try:
            cursor = self.db.connection.cursor(dictionary=True)
            cursor.execute("SELECT product_id, stock_quantity FROM products WHERE name = %s", (product_name,))
            result = cursor.fetchone()

            if not result:
                cursor.close()
                QMessageBox.warning(self, "Product Not Found", f"Product '{product_name}' not found.")
                return

            product_id = result['product_id']
            current_stock = result['stock_quantity'] if result['stock_quantity'] is not None else 0
            cursor.close()

            dialog = AddStockDialog(product_name, current_stock, self)

            if dialog.exec() == QDialog.DialogCode.Accepted:
                quantity = dialog.quantity_to_add

                success, new_stock, message = self.db.add_stock(
                    product_id=product_id,
                    quantity=quantity,
                    cashier=self.cashier_name,
                    notes=f"Manual restock via Stock Management"
                )

                if success:
                    show_message(
                        self,
                        "Stock Updated",
                        f"Successfully added {quantity} units to {product_name}!\n\nNew Stock: {new_stock} units"
                    )
                    print(f"✅ Stock added: +{quantity} for {product_name}")
                    self.load_products()
                else:
                    QMessageBox.critical(self, "Error", message)

        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Failed to add stock: {e}")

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

    def go_to_sales(self):
        if self.main_window:
            if hasattr(self.main_window, 'sales_window'):
                self.main_window.sales_window.refresh_sales_data()
            self.main_window.show_sales()

class AddStockDialog(QDialog):
    """Dialog for adding stock quantity to a product"""
    def __init__(self, product_name, current_stock, parent=None):
        super().__init__(parent)
        self.product_name = product_name
        self.current_stock = current_stock
        self.quantity_to_add = 0
        self.setWindowTitle("Add Stock")
        self.setFixedSize(500, 480)
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {COLORS['white']};
                border-radius: 15px;
            }}
        """)
        self.center_on_screen()
        self._setup_ui()

    def center_on_screen(self):
        """Center the dialog on screen"""
        screen = QApplication.primaryScreen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(25)

        # Title
        title = QLabel("Add Stock Quantity")
        title.setFont(QFont(APP_FONT_FAMILY, 22, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(f"color: {COLORS['dark_brown']}; background: transparent;")
        layout.addWidget(title)

        # Product info container (no frame, just labels)
        product_label = QLabel(f"Product: {self.product_name}")
        product_label.setFont(QFont(APP_FONT_FAMILY, 16, QFont.Weight.Bold))
        product_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        product_label.setFixedHeight(60)
        product_label.setStyleSheet(f"""
            QLabel {{
                background: {COLORS['light_bg']};
                border: 3px solid {COLORS['dark_brown']};
                border-radius: 12px;
                padding: 15px;
                color: {COLORS['dark_brown']};
            }}
        """)
        product_label.setWordWrap(True)
        layout.addWidget(product_label)

        # Current stock display
        current_stock_label = QLabel(f"Current Stock: {self.current_stock} units")
        current_stock_label.setFont(QFont(APP_FONT_FAMILY, 14, QFont.Weight.Bold))
        current_stock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        current_stock_label.setFixedHeight(50)
        current_stock_label.setStyleSheet(f"""
            QLabel {{
                background: {COLORS['light_bg']};
                border: 3px solid {COLORS['dark_brown']};
                border-radius: 12px;
                padding: 12px;
                color: {COLORS['dark_brown']};
            }}
        """)
        layout.addWidget(current_stock_label)

        # Quantity spinbox with custom +/- buttons
        self.quantity_spinbox = QSpinBox()
        self.quantity_spinbox.setRange(1, 9999)
        self.quantity_spinbox.setValue(1)
        self.quantity_spinbox.setFixedHeight(60)
        self.quantity_spinbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.quantity_spinbox.setButtonSymbols(QSpinBox.ButtonSymbols.NoButtons)  # Hide default arrows

        # Container for the spinbox with +/- buttons
        container = QWidget()
        container_layout = QHBoxLayout(container)
        container_layout.setSpacing(0)
        container_layout.setContentsMargins(0, 0, 0, 0)

        # Minus button (left side)
        minus_btn = QPushButton("−")
        minus_btn.setFixedSize(50, 60)
        minus_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        minus_btn.clicked.connect(lambda: self.quantity_spinbox.stepDown())
        minus_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: white;
                font-size: 28px;
                font-weight: bold;
                border: 3px solid {COLORS['dark_brown']};
                border-top-left-radius: 12px;
                border-bottom-left-radius: 12px;
                border-right: none;
            }}
            QPushButton:hover {{
                background: #5a4233;
            }}
            QPushButton:pressed {{
                background: #3a2819;
            }}
        """)

        # Spinbox in the middle
        self.quantity_spinbox.setStyleSheet(f"""
            QSpinBox {{
                background: {COLORS['white']};
                border-top: 3px solid {COLORS['dark_brown']};
                border-bottom: 3px solid {COLORS['dark_brown']};
                padding: 10px;
                font-family: {APP_FONT_FAMILY};
                font-size: 20px;
                font-weight: bold;
                color: {COLORS['dark_brown']};
            }}
        """)

        # Plus button (right side)
        plus_btn = QPushButton("+")
        plus_btn.setFixedSize(50, 60)
        plus_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        plus_btn.clicked.connect(lambda: self.quantity_spinbox.stepUp())
        plus_btn.setStyleSheet(f"""
            QPushButton {{
                background: {COLORS['dark_brown']};
                color: white;
                font-size: 28px;
                font-weight: bold;
                border: 3px solid {COLORS['dark_brown']};
                border-top-right-radius: 12px;
                border-bottom-right-radius: 12px;
                border-left: none;
            }}
            QPushButton:hover {{
                background: #5a4233;
            }}
            QPushButton:pressed {{
                background: #3a2819;
            }}
        """)

        # Add all to container
        container_layout.addWidget(minus_btn)
        container_layout.addWidget(self.quantity_spinbox, 1)
        container_layout.addWidget(plus_btn)

        # Add container to main layout
        layout.addWidget(container)

        # Preview of new stock
        self.preview_label = QLabel(f"New Stock: {self.current_stock + 1} units")
        self.preview_label.setFont(QFont(APP_FONT_FAMILY, 12))
        self.preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview_label.setStyleSheet(f"""
            color: {COLORS['accent_green']}; 
            background: {COLORS['light_bg']}; 
            padding: 10px;
            border-radius: 8px;
            font-weight: bold;
        """)
        layout.addWidget(self.preview_label)

        # Update preview when quantity changes
        self.quantity_spinbox.valueChanged.connect(self.update_preview)

        layout.addStretch()

        # Action buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)

        # Cancel button
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setFixedHeight(55)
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
        btn_layout.addWidget(cancel_btn)

        # Add Stock button
        add_btn = QPushButton("Add Stock")
        add_btn.setFixedHeight(55)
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
            QPushButton:pressed {{
                background: #2d6b30;
            }}
        """)
        add_btn.clicked.connect(self.confirm_add_stock)
        add_btn.setDefault(True)
        btn_layout.addWidget(add_btn)

        layout.addLayout(btn_layout)

    def update_preview(self, value):
        """Update the preview label when spinbox value changes"""
        new_stock = self.current_stock + value
        self.preview_label.setText(f"New Stock: {new_stock} units")

    def confirm_add_stock(self):
        """Confirm and save the quantity"""
        self.quantity_to_add = self.quantity_spinbox.value()
        new_stock = self.current_stock + self.quantity_to_add

        show_message(
            self,
            "Stock Added",
            f"Successfully added {self.quantity_to_add} units to {self.product_name}!\n\n"
            f"Previous Stock: {self.current_stock} units\n"
            f"Added: {self.quantity_to_add} units\n"
            f"New Stock: {new_stock} units"
        )

        self.accept()