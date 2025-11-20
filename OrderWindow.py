import tkinter as tk
from tkinter import ttk, messagebox
from CoffeeShopDB import ProductManager, OrderManager
from ReceiptViewer import ReceiptViewer
from datetime import datetime
from Config import *


class OrderManagementWindow:
    """Order Management Window Class"""

    def __init__(self, parent, load_products_callback):
        """
        Initialize Order Management Window

        Args:
            parent: Parent window (main application)
            load_products_callback: Callback function to load products
        """
        self.parent = parent
        self.load_products_callback = load_products_callback
        self.win = None

    def open(self):
        """Open the Order Management window"""
        self.win = tk.Toplevel(self.parent)
        self.win.title("Order Management")
        self.win.geometry("950x600")
        self.win.config(bg=BACKGROUND)
        self.win.resizable(False, False)

        tk.Label(
            self.win, text="Order Management",
            bg=SECONDARY, fg=WHITE,
            font=("Arial Rounded MT Bold", 14),
            width=120, pady=10
        ).pack(pady=(10, 10))

        main_frame = tk.Frame(self.win, bg=BACKGROUND)
        main_frame.pack(fill="both", expand=True, padx=12, pady=10)

        # Create available products panel
        self._create_available_products(main_frame)

        # Create cart panel
        self._create_cart(main_frame)

        # Create total label
        self._create_total_label(main_frame)

        # Create action buttons
        self._create_action_buttons(main_frame)

    def _create_available_products(self, main_frame):
        """Create available products panel"""
        avail_frame = tk.LabelFrame(main_frame, text="Available Products",
                                    bg=CARD_BG, font=("Poppins", 11, "bold"))
        avail_frame.grid(row=0, column=0, padx=10, sticky="nsew")

        cols = ("Product", "Category", "Price", "Stock")
        self.avail_table = ttk.Treeview(avail_frame, columns=cols,
                                        show="headings", height=18)

        for c in cols:
            self.avail_table.heading(c, text=c)
            width = 85 if c in ("Product", "Category") else 100
            self.avail_table.column(c, width=width, anchor="center")

        self.avail_table.pack(side="left", fill="both", expand=True,
                              padx=(10, 0), pady=10)

        sb = ttk.Scrollbar(avail_frame, orient="vertical",
                           command=self.avail_table.yview)
        sb.pack(side="right", fill="y", padx=(0, 5), pady=5)
        self.avail_table.config(yscrollcommand=sb.set)

        # Load products
        self.load_products_callback(self.avail_table)

    def _create_cart(self, main_frame):
        """Create shopping cart panel"""
        checkout = tk.LabelFrame(main_frame, text="Order Cart",
                                 bg=CARD_BG, font=("Poppins", 11, "bold"))
        checkout.grid(row=0, column=1, padx=10, sticky="nsew")

        cart_cols = ("Product", "Unit Price", "Qty", "Total Price")
        self.cart_table = ttk.Treeview(checkout, columns=cart_cols,
                                       show="headings", height=12)

        for c in cart_cols:
            self.cart_table.heading(c, text=c)
            width = 85 if c == "Product" else 100
            self.cart_table.column(c, width=width, anchor="center")

        self.cart_table.pack(side="left", fill="both", expand=True,
                             padx=(10, 0), pady=10)

        sb2 = ttk.Scrollbar(checkout, orient="vertical",
                            command=self.cart_table.yview)
        sb2.pack(side="right", fill="y", padx=(0, 5), pady=5)
        self.cart_table.config(yscrollcommand=sb2.set)

    def _create_total_label(self, main_frame):
        """Create total amount label"""
        total_frame = tk.Frame(main_frame, bg=BACKGROUND)
        total_frame.grid(row=0, column=1, sticky="se", padx=20, pady=20)

        self.total_label = tk.Label(total_frame, text="Total: ₱0.00", bg=CARD_BG,
                                    font=("Poppins", 14, "bold"), fg=SECONDARY,
                                    padx=15, pady=8)
        self.total_label.pack()

    def _create_action_buttons(self, main_frame):
        """Create action buttons"""
        bot_buttn = tk.Frame(main_frame, bg=BACKGROUND)
        bot_buttn.grid(row=1, column=0, columnspan=2, pady=10, sticky="we")

        # Left side - Add to Cart
        left_btns = tk.Frame(bot_buttn, bg=BACKGROUND)
        left_btns.pack(side="left", padx=10)

        add_btn = tk.Button(
            left_btns, text="➕ Add to Cart", bg=BUTTON_BROWN, fg=WHITE,
            font=("Poppins", 10, "bold"), activebackground=ACCENT,
            relief="raised", cursor="hand2", width=20,
            command=self._add_to_cart
        )
        add_btn.pack(side="left", padx=5)

        # Right side - Cart actions
        right_bttn = tk.Frame(bot_buttn, bg=BACKGROUND)
        right_bttn.pack(side="right", padx=10)

        remove_btn = tk.Button(
            right_bttn, text="🗑️ Remove", bg=BUTTON_RED, fg=WHITE,
            font=("Poppins", 10, "bold"), activebackground="#B71C1C",
            relief="raised", cursor="hand2", width=15,
            command=self._remove_from_cart
        )
        remove_btn.pack(side="left", padx=5)

        update_btn = tk.Button(
            right_bttn, text="✏️ Update", bg=PINK, fg=WHITE,
            font=("Poppins", 10, "bold"), activebackground="#A65959",
            relief="raised", cursor="hand2", width=15,
            command=self._update_cart_item
        )
        update_btn.pack(side="left", padx=5)

        clear_btn = tk.Button(
            right_bttn, text="🧹 Clear Cart", bg=BUTTON_GREEN, fg=WHITE,
            font=("Poppins", 10, "bold"), activebackground="#4A7554",
            relief="raised", cursor="hand2", width=15,
            command=self._clear_cart
        )
        clear_btn.pack(side="left", padx=5)

        checkout_btn = tk.Button(
            right_bttn, text="💳 Checkout", bg=ACCENT, fg=WHITE,
            font=("Poppins", 10, "bold"), activebackground="#A67C5B",
            relief="raised", cursor="hand2", width=15,
            command=self._checkout_order
        )
        checkout_btn.pack(side="left", padx=5)

    def _update_total(self):
        """Update cart total"""
        total = 0
        for item in self.cart_table.get_children():
            values = self.cart_table.item(item)['values']
            total += float(values[3].replace("₱", "").replace(",", ""))
        self.total_label.config(text=f"Total: ₱{total:,.2f}")
        return total

    def _add_to_cart(self):
        """Add selected product to cart"""
        selection = self.avail_table.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a product to add!")
            return

        item = self.avail_table.item(selection[0])
        values = item["values"]
        product_name = values[0]
        price = float(values[2])
        stock = int(values[3])

        if stock <= 0:
            messagebox.showerror("Error", "Product is out of stock!")
            return

        # Show quantity input dialog
        self._show_quantity_dialog(product_name, price, stock, mode="add")

    def _show_quantity_dialog(self, product_name, price, stock, mode="add", current_qty=1):
        """Show dialog to input quantity"""
        qty_win = tk.Toplevel(self.win)
        qty_win.title("Enter Quantity" if mode == "add" else "Update Quantity")
        qty_win.geometry("300x150")
        qty_win.config(bg=BACKGROUND)
        qty_win.resizable(False, False)
        qty_win.grab_set()

        tk.Label(qty_win,
                 text=f"{'Enter' if mode == 'add' else 'Update'} quantity for {product_name}:",
                 bg=BACKGROUND, font=("Poppins", 10)).pack(pady=20)

        qty_entry = tk.Entry(qty_win, width=10, font=("Poppins", 12))
        qty_entry.pack(pady=10)
        qty_entry.insert(0, str(current_qty))
        qty_entry.focus()
        qty_entry.select_range(0, tk.END)

        def confirm():
            try:
                qty = int(qty_entry.get())
                if qty <= 0:
                    messagebox.showerror("Error", "Quantity must be greater than 0!")
                    return
                if qty > stock:
                    messagebox.showerror("Error", f"Only {stock} items available!")
                    return

                if mode == "add":
                    self._process_add_to_cart(product_name, price, qty, stock)
                else:
                    self._process_update_cart(product_name, price, qty)

                qty_win.destroy()

            except ValueError:
                messagebox.showerror("Error", "Please enter a valid quantity!")

        qty_entry.bind('<Return>', lambda e: confirm())

        btn_frame = tk.Frame(qty_win, bg=BACKGROUND)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Confirm", bg=BUTTON_BROWN, fg=WHITE,
                  font=("Poppins", 10, "bold"), width=10,
                  command=confirm).pack(side="left", padx=5)

        tk.Button(btn_frame, text="Cancel", bg=BUTTON_RED, fg=WHITE,
                  font=("Poppins", 10, "bold"), width=10,
                  command=qty_win.destroy).pack(side="left", padx=5)

    def _process_add_to_cart(self, product_name, price, qty, stock):
        """Process adding item to cart"""
        # Check if product already in cart
        for cart_item in self.cart_table.get_children():
            cart_values = self.cart_table.item(cart_item)['values']
            if cart_values[0] == product_name:
                # Update existing item
                current_qty = int(cart_values[2])
                new_qty = current_qty + qty
                if new_qty > stock:
                    messagebox.showerror("Error", f"Only {stock} items available!")
                    return
                total_price = price * new_qty
                self.cart_table.item(cart_item, values=(
                    product_name,
                    f"₱{price:,.2f}",
                    new_qty,
                    f"₱{total_price:,.2f}"
                ))
                self._update_total()
                return

        # Add new item to cart
        total_price = price * qty
        self.cart_table.insert("", "end", values=(
            product_name,
            f"₱{price:,.2f}",
            qty,
            f"₱{total_price:,.2f}"
        ))
        self._update_total()

    def _remove_from_cart(self):
        """Remove selected item from cart"""
        selection = self.cart_table.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an item to remove!")
            return

        self.cart_table.delete(selection[0])
        self._update_total()

    def _clear_cart(self):
        """Clear all items from cart"""
        if not self.cart_table.get_children():
            messagebox.showinfo("Info", "Cart is already empty!")
            return

        confirm = messagebox.askyesno("Confirm", "Clear all items from cart?")
        if confirm:
            for item in self.cart_table.get_children():
                self.cart_table.delete(item)
            self._update_total()

    def _update_cart_item(self):
        """Update quantity of selected cart item"""
        selection = self.cart_table.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an item to update!")
            return

        item = self.cart_table.item(selection[0])
        values = item["values"]
        product_name = values[0]
        unit_price = float(values[1].replace("₱", "").replace(",", ""))
        current_qty = int(values[2])

        # Get available stock
        product = ProductManager.get_product_by_name(product_name)
        if not product:
            messagebox.showerror("Error", "Product not found!")
            return

        available_stock = product[3]
        self.selected_cart_item = selection[0]

        # Show quantity dialog
        self._show_quantity_dialog(product_name, unit_price, available_stock,
                                   mode="update", current_qty=current_qty)

    def _process_update_cart(self, product_name, unit_price, new_qty):
        """Process cart item update"""
        new_total = unit_price * new_qty
        self.cart_table.item(self.selected_cart_item, values=(
            product_name,
            f"₱{unit_price:,.2f}",
            new_qty,
            f"₱{new_total:,.2f}"
        ))
        self._update_total()

    def _checkout_order(self):
        """Process the order with payment and generate receipt"""
        if not self.cart_table.get_children():
            messagebox.showwarning("Warning", "Cart is empty!")
            return

        # Show payment dialog
        self._show_payment_dialog()

    def _show_payment_dialog(self):
        """Show payment dialog to collect payment information"""
        pay_win = tk.Toplevel(self.win)
        pay_win.title("Payment Information")
        pay_win.geometry("400x350")
        pay_win.config(bg=BACKGROUND)
        pay_win.resizable(False, False)
        pay_win.grab_set()

        # Calculate total
        total_amount = self._update_total()

        tk.Label(
            pay_win,
            text="Payment Details",
            bg=SECONDARY,
            fg=WHITE,
            font=("Poppins", 12, "bold"),
            pady=10
        ).pack(fill="x")

        form_frame = tk.Frame(pay_win, bg=BACKGROUND)
        form_frame.pack(pady=20, padx=20, fill="both")

        # Total Amount Display
        tk.Label(
            form_frame,
            text=f"Total Amount: ₱{total_amount:,.2f}",
            bg=BACKGROUND,
            font=("Poppins", 12, "bold"),
            fg=SECONDARY
        ).grid(row=0, column=0, columnspan=2, pady=10)

        # Payment Method
        tk.Label(form_frame, text="Payment Method:", bg=BACKGROUND).grid(
            row=2, column=0, sticky="w", pady=5)
        payment_combo = ttk.Combobox(
            form_frame,
            values=["Cash", "Credit Card", "Debit Card", "E-Wallet", "Other"],
            state="readonly",
            width=23
        )
        payment_combo.set("Cash")
        payment_combo.grid(row=2, column=1, pady=5, padx=5)

        # Amount Paid
        tk.Label(form_frame, text="Amount Paid:", bg=BACKGROUND).grid(
            row=3, column=0, sticky="w", pady=5)
        amount_entry = tk.Entry(form_frame, width=25)
        amount_entry.insert(0, str(total_amount))
        amount_entry.grid(row=3, column=1, pady=5, padx=5)

        # Change Display
        change_label = tk.Label(
            form_frame,
            text=f"Change: ₱0.00",
            bg=BACKGROUND,
            font=("Poppins", 11, "bold"),
            fg=BUTTON_GREEN
        )
        change_label.grid(row=4, column=0, columnspan=2, pady=10)

        # Update change when amount paid changes
        def update_change(*args):
            try:
                paid = float(amount_entry.get())
                change = paid - total_amount
                if change >= 0:
                    change_label.config(text=f"Change: ₱{change:,.2f}", fg=BUTTON_GREEN)
                else:
                    change_label.config(text=f"Insufficient: ₱{abs(change):,.2f}", fg=BUTTON_RED)
            except ValueError:
                change_label.config(text="Invalid amount", fg=BUTTON_RED)

        amount_entry.bind('<KeyRelease>', update_change)

        # Buttons
        btn_frame = tk.Frame(pay_win, bg=BACKGROUND)
        btn_frame.pack(pady=10)

        def process_payment():
            try:
                payment_method = payment_combo.get()
                amount_paid = float(amount_entry.get())

                if amount_paid < total_amount:
                    messagebox.showerror("Error", "Insufficient payment amount!")
                    return

                # Prepare order data
                order_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                order_items = []

                for item in self.cart_table.get_children():
                    values = self.cart_table.item(item)['values']
                    product_name = values[0]
                    unit_price = float(values[1].replace("₱", "").replace(",", ""))
                    quantity = int(values[2])
                    order_items.append((product_name, quantity, unit_price))

                # Create order with receipt
                result = OrderManager.create_order_with_receipt(
                    order_date, total_amount, order_items,
                    payment_method, amount_paid
                )

                if result:
                    order_id, receipt_id, receipt_number = result
                    pay_win.destroy()

                    messagebox.showinfo(
                        "Success",
                        f"Order #{order_id} completed successfully!\n"
                        f"Receipt: {receipt_number}\n"
                        f"Total: ₱{total_amount:,.2f}\n"
                        f"Paid: ₱{amount_paid:,.2f}\n"
                        f"Change: ₱{(amount_paid - total_amount):,.2f}"
                    )

                    # Clear cart and refresh
                    for item in self.cart_table.get_children():
                        self.cart_table.delete(item)
                    self._update_total()
                    self.load_products_callback(self.avail_table)

                    # Show receipt
                    ReceiptViewer.show_receipt(receipt_number)

            except ValueError:
                messagebox.showerror("Error", "Please enter a valid payment amount!")
            except Exception as e:
                messagebox.showerror("Error", f"Payment processing failed: {e}")

        tk.Button(
            btn_frame,
            text="✓ Process Payment",
            bg=BUTTON_GREEN,
            fg=WHITE,
            font=("Poppins", 10, "bold"),
            width=15,
            command=process_payment
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="✕ Cancel",
            bg=BUTTON_RED,
            fg=WHITE,
            font=("Poppins", 10, "bold"),
            width=15,
            command=pay_win.destroy
        ).pack(side="left", padx=5)