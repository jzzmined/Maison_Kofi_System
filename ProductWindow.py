import tkinter as tk
from tkinter import ttk, messagebox
from CoffeeShopDB import ProductManager
from Config import *


class ProductManagementWindow:
    """Product Management Window Class"""

    def __init__(self, parent, load_products_callback):
        """
        Initialize Product Management Window

        Args:
            parent: Parent window (main application)
            load_products_callback: Callback function to load products into treeview
        """
        self.parent = parent
        self.load_products_callback = load_products_callback
        self.win = None

    def open(self):
        """Open the Product Management window"""
        self.win = tk.Toplevel(self.parent)
        self.win.title("Product Management")
        self.win.geometry("1000x500")
        self.win.config(bg=BACKGROUND)
        self.win.resizable(False, False)

        tk.Label(
            self.win, text="Product Management",
            bg=SECONDARY, fg=WHITE,
            font=("Arial Rounded MT Bold", 14),
            width=80, pady=10
        ).pack(pady=(10, 10))

        container = tk.Frame(self.win, bg=BACKGROUND)
        container.pack(fill="both", expand=True, padx=12, pady=8)

        # Create input form
        self._create_input_form(container)

        # Create product list table
        self._create_product_table(container)

    def _create_input_form(self, container):
        """Create the input form for adding/editing products"""
        form = tk.LabelFrame(container, text="Add / Edit Product", bg=CARD_BG,
                             font=("Poppins", 11, "bold"))
        form.grid(row=0, column=0, padx=15, pady=10, sticky="n")

        # Product Name
        tk.Label(form, text="Product Name:", bg=CARD_BG).grid(
            row=0, column=0, sticky="w", padx=8, pady=6)
        self.name_entry = tk.Entry(form, width=30)
        self.name_entry.grid(row=0, column=1, padx=8, pady=6)

        # Category
        tk.Label(form, text="Category:", bg=CARD_BG).grid(
            row=1, column=0, sticky="w", padx=8, pady=6)
        self.cat_entry = tk.Entry(form, width=30)
        self.cat_entry.grid(row=1, column=1, padx=8, pady=6)

        # Price
        tk.Label(form, text="Price (₱):", bg=CARD_BG).grid(
            row=2, column=0, sticky="w", padx=8, pady=6)
        self.price_entry = tk.Entry(form, width=30)
        self.price_entry.grid(row=2, column=1, padx=8, pady=6)

        # Stock
        tk.Label(form, text="Stock Quantity:", bg=CARD_BG).grid(
            row=3, column=0, sticky="w", padx=8, pady=6)
        self.stock_entry = tk.Entry(form, width=30)
        self.stock_entry.grid(row=3, column=1, padx=8, pady=6)

        # Action Buttons
        self._create_action_buttons(form)

    def _create_product_table(self, container):
        """Create the product list table"""
        list_frame = tk.LabelFrame(container, text="Products List", bg=CARD_BG,
                                   font=("Poppins", 11, "bold"))
        list_frame.grid(row=0, column=1, padx=12, pady=8, sticky="nsew")

        cols = ("Name", "Category", "Price", "Stock")
        self.product_table = ttk.Treeview(list_frame, columns=cols,
                                          show="headings", height=15)

        for c in cols:
            self.product_table.heading(c, text=c)
            width = 100 if c in ("Name", "Category") else 90
            self.product_table.column(c, width=width, anchor="center")

        self.product_table.pack(side="left", fill="both", expand=True,
                                padx=(10, 0), pady=10)

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical",
                                  command=self.product_table.yview)
        scrollbar.pack(side="right", fill="y", padx=(0, 5), pady=5)
        self.product_table.config(yscrollcommand=scrollbar.set)

        # Double-click to edit
        self.product_table.bind("<Double-1>", lambda e: self._load_selected_product())

        # Load initial data
        self.load_products_callback(self.product_table)

    def _create_action_buttons(self, form):
        """Create action buttons (Add, Update, Delete)"""
        add_btn = tk.Button(form, text="➕ ADD", bg=BUTTON_BROWN, fg=WHITE,
                            font=("Poppins", 10, "bold"), command=self._add_product)
        add_btn.grid(row=4, column=0, padx=8, pady=12, sticky="we")

        update_btn = tk.Button(form, text="✏️ UPDATE", bg=BUTTON_GREEN, fg=WHITE,
                               font=("Poppins", 10, "bold"), command=self._update_product)
        update_btn.grid(row=4, column=1, padx=5, pady=5, sticky="we")

        delete_btn = tk.Button(form, text="❌ DELETE", bg=BUTTON_RED, fg=WHITE,
                               font=("Poppins", 10, "bold"), command=self._delete_product)
        delete_btn.grid(row=5, column=0, columnspan=2, padx=8, pady=5, sticky="we")

    def _clear_entries(self):
        """Clear all entry fields"""
        self.name_entry.delete(0, tk.END)
        self.cat_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)
        self.stock_entry.delete(0, tk.END)

    def _validate_inputs(self):
        """Validate entry inputs"""
        name = self.name_entry.get().strip()
        category = self.cat_entry.get().strip()
        price = self.price_entry.get().strip()
        stock = self.stock_entry.get().strip()

        if not name or not category or not price or not stock:
            messagebox.showerror("Error", "All fields are required!")
            return None

        try:
            price_val = float(price)
            if price_val <= 0:
                messagebox.showerror("Error", "Price must be greater than 0!")
                return None
        except ValueError:
            messagebox.showerror("Error", "Price must be a valid number!")
            return None

        try:
            stock_val = int(stock)
            if stock_val < 0:
                messagebox.showerror("Error", "Stock cannot be negative!")
                return None
        except ValueError:
            messagebox.showerror("Error", "Stock must be a valid integer!")
            return None

        return {
            "name": name,
            "category": category,
            "price": price_val,
            "stock": stock_val
        }

    def _add_product(self):
        """Add a new product to database"""
        product_data = self._validate_inputs()
        if not product_data:
            return

        success = ProductManager.add_product(
            product_data["name"],
            product_data["category"],
            product_data["price"],
            product_data["stock"]
        )

        if success:
            messagebox.showinfo("Success",
                                f"Product '{product_data['name']}' added successfully!")
            self._clear_entries()
            self.load_products_callback(self.product_table)

    def _load_selected_product(self):
        """Load selected product data into entry fields"""
        selection = self.product_table.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a product to edit!")
            return None

        item = self.product_table.item(selection[0])
        values = item["values"]

        self._clear_entries()
        self.name_entry.insert(0, values[0])
        self.cat_entry.insert(0, values[1])
        self.price_entry.insert(0, str(values[2]))
        self.stock_entry.insert(0, values[3])

        return values[0]  # Return original name

    def _update_product(self):
        """Update an existing product"""
        original_name = self._load_selected_product()
        if not original_name:
            return

        product_data = self._validate_inputs()
        if not product_data:
            return

        success = ProductManager.update_product(
            original_name,
            product_data["name"],
            product_data["category"],
            product_data["price"],
            product_data["stock"]
        )

        if success:
            messagebox.showinfo("Success",
                                f"Product '{product_data['name']}' updated successfully!")
            self._clear_entries()
            self.load_products_callback(self.product_table)

    def _delete_product(self):
        """Delete selected product"""
        selection = self.product_table.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a product to delete!")
            return

        item = self.product_table.item(selection[0])
        product_name = item["values"][0]

        confirm = messagebox.askyesno("Confirm Delete",
                                      f"Are you sure you want to delete '{product_name}'?")
        if confirm:
            success = ProductManager.delete_product(product_name)

            if success:
                messagebox.showinfo("Success",
                                    f"Product '{product_name}' deleted successfully!")
                self._clear_entries()
                self.load_products_callback(self.product_table)