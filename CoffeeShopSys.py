import tkinter as tk
from tkinter import messagebox
from CoffeeShopDB import DatabaseConnection
from FinalProject.ProductWindow import ProductManagementWindow
from ProductWindow import ProductManager
from OrderWindow import OrderManagementWindow
from ReportsBillingWindow import ReportsBillingWindow
from Config import *


class CoffeeShopApp(tk.Tk):
    """Main Application Window"""

    def __init__(self):
        super().__init__()

        # Configure main window
        self.title(APP_TITLE)
        self.geometry(MAIN_WINDOW_SIZE)
        self.config(bg=BACKGROUND)
        self.resizable(False, False)

        # Test database connection on startup
        if not self._test_database_connection():
            messagebox.showerror("Error",
                                 "Cannot connect to database! Please check your database settings.")
            self.destroy()
            return

        # Create UI
        self._create_header()
        self._create_dashboard()

    def _test_database_connection(self):
        """Test database connection on startup"""
        connection = DatabaseConnection.create_connection()
        if connection:
            DatabaseConnection.close_connection(connection)
            return True
        return False

    def _create_header(self):
        """Create application header"""
        # Application Title
        title = tk.Label(
            self,
            text=APP_NAME,
            font=TITLE_FONT,
            bg=BACKGROUND,
            fg=SECONDARY
        )
        title.pack(pady=(10, 5))

        # Dashboard Label
        main = tk.Label(
            self,
            text="Main Dashboard",
            bg=SECONDARY,
            fg=WHITE,
            font=HEADER_FONT,
            width=70,
        )
        main.pack(pady=(20, 20))

    def _create_dashboard(self):
        """Create main dashboard with navigation buttons"""
        frame = tk.Frame(self, bg=BACKGROUND)
        frame.pack(expand=False)

        # Button styling
        button_width = 26
        button_height = 4

        # Product Management Button
        btn_product = tk.Button(
            frame,
            text="📦 PRODUCT MANAGEMENT",
            bg=BUTTON_BROWN,
            fg=WHITE,
            font=BUTTON_FONT,
            width=button_width,
            height=button_height,
            relief="flat",
            bd=0,
            activebackground=ACCENT,
            activeforeground=WHITE,
            command=self.open_product_management
        )
        btn_product.grid(row=0, column=0, padx=20, pady=10)

        # Order Management Button
        btn_order = tk.Button(
            frame,
            text="🧾 TAKE ORDERS",
            bg=ACCENT,
            fg=WHITE,
            font=BUTTON_FONT,
            width=button_width,
            height=button_height,
            relief="flat",
            bd=0,
            activebackground=BUTTON_BROWN,
            activeforeground=WHITE,
            command=self.open_order_management
        )
        btn_order.grid(row=0, column=1, padx=20, pady=10)

        # Reports Button
        btn_reports = tk.Button(
            frame,
            text="📊 REPORTS & BILLING\nView Sales Reports",
            bg=BUTTON_GREEN,
            fg=WHITE,
            font=BUTTON_FONT,
            width=button_width,
            height=button_height,
            relief="flat",
            bd=0,
            activebackground=PRIMARY,
            activeforeground=WHITE,
            command=self.open_reports_billing
        )
        btn_reports.grid(row=2, column=0, padx=20, pady=10)

        # Exit Button
        btn_exit = tk.Button(
            frame,
            text="🚪 EXIT SYSTEM",
            bg=BUTTON_RED,
            fg=WHITE,
            font=BUTTON_FONT,
            width=button_width,
            height=button_height,
            relief="flat",
            bd=0,
            activebackground="#B71C1C",
            activeforeground=WHITE,
            command=self.exit_application
        )
        btn_exit.grid(row=2, column=1, padx=20, pady=10)

        # Center alignment
        frame.grid_rowconfigure(0, weight=1)
        frame.grid_columnconfigure((0, 1), weight=1)

    def load_products(self, treeview=None):
        """
        Load products from database into treeview
        This is a shared method used by multiple windows
        """
        if treeview is None:
            return

        products = ProductManager.get_all_products()

        # Clear existing items
        for item in treeview.get_children():
            treeview.delete(item)

        # Insert new items (skip ProductID from display)
        for row in products:
            treeview.insert('', 'end', values=row[1:])

    def open_product_management(self):
        """Open Product Management window"""
        window = ProductManagementWindow(self, self.load_products)
        window.open()

    def open_order_management(self):
        """Open Order Management window"""
        window = OrderManagementWindow(self, self.load_products)
        window.open()

    def open_reports_billing(self):
        """Open Reports & Billing window"""
        window = ReportsBillingWindow(self)
        window.open()

    def exit_application(self):
        """Exit the application"""
        confirm = messagebox.askyesno("Exit", "Are you sure you want to exit?")
        if confirm:
            self.destroy()


# Application Entry Point
if __name__ == "__main__":
    app = CoffeeShopApp()
    app.mainloop()