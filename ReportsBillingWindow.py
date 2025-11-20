import tkinter as tk
from tkinter import ttk, messagebox
from CoffeeShopDB import OrderManager
from datetime import datetime
import csv
from Config import *


class ReportsBillingWindow:
    """Reports & Billing Window Class"""

    def __init__(self, parent):
        """
        Initialize Reports & Billing Window

        Args:
            parent: Parent window (main application)
        """
        self.parent = parent
        self.win = None

    def open(self):
        """Open the Reports & Billing window"""
        self.win = tk.Toplevel(self.parent)
        self.win.title("Reports & Billing")
        self.win.geometry("900x600")
        self.win.config(bg=BACKGROUND)
        self.win.resizable(False, False)

        # Header
        tk.Label(
            self.win, text="Reports & Billing",
            bg=SECONDARY, fg=WHITE,
            font=("Arial Rounded MT Bold", 14),
            width=80, pady=8
        ).pack(pady=(0, 10))

        header = tk.Label(self.win, text="📊 Sales Report", bg=BUTTON_BROWN,
                          fg=WHITE, font=("Poppins", 12, "bold"), width=80)
        header.pack(pady=5)

        # Create filter controls
        self._create_filter_controls()

        # Create report table
        self._create_report_table()

        # Create summary
        self._create_summary()

        # Load initial data
        self._load_reports()

    def _create_filter_controls(self):
        """Create filter controls"""
        filter_frame = tk.Frame(self.win, bg=BACKGROUND)
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Filter by:", bg=BACKGROUND,
                 font=("Poppins", 9)).grid(row=0, column=0, padx=5)

        self.filter_combo = ttk.Combobox(filter_frame,
                                         values=["All Orders", "Today",
                                                 "This Week", "This Month"],
                                         width=18, state="readonly")
        self.filter_combo.set("All Orders")
        self.filter_combo.grid(row=0, column=1, padx=5)

        tk.Label(filter_frame, text="Date (YYYY-MM-DD):", bg=BACKGROUND,
                 font=("Poppins", 9)).grid(row=0, column=2, padx=5)

        self.date_entry = tk.Entry(filter_frame, width=15)
        self.date_entry.grid(row=0, column=3, padx=5)

        # Filter buttons
        filter_btn = tk.Button(filter_frame, text="🔍 Apply Filter",
                               bg=BUTTON_BROWN, fg=WHITE,
                               font=("Poppins", 9, "bold"),
                               command=self._apply_filter)
        filter_btn.grid(row=0, column=4, padx=5)

        export_btn = tk.Button(filter_frame, text="📁 Export CSV",
                               bg=BUTTON_GREEN, fg=WHITE,
                               font=("Poppins", 9, "bold"),
                               command=self._export_csv)
        export_btn.grid(row=0, column=5, padx=5)

        detail_btn = tk.Button(filter_frame, text="👁️ View Details",
                               bg=ACCENT, fg=WHITE,
                               font=("Poppins", 9, "bold"),
                               command=self._view_order_details)
        detail_btn.grid(row=0, column=6, padx=5)

    def _create_report_table(self):
        """Create report table"""
        report_frame = tk.Frame(self.win, bg=CARD_BG)
        report_frame.pack(pady=10, padx=20, fill="both", expand=True)

        cols = ("Order ID", "Date", "Items", "Total (₱)")
        self.report_table = ttk.Treeview(report_frame, columns=cols,
                                         show="headings", height=15)

        for col in cols:
            self.report_table.heading(col, text=col)
            if col == "Order ID":
                self.report_table.column(col, width=80, anchor="center")
            elif col == "Date":
                self.report_table.column(col, width=150, anchor="center")
            elif col == "Items":
                self.report_table.column(col, width=300, anchor="w")
            else:
                self.report_table.column(col, width=120, anchor="center")

        self.report_table.pack(side="left", fill="both", expand=True,
                               padx=10, pady=10)

        scrollbar = ttk.Scrollbar(report_frame, orient="vertical",
                                  command=self.report_table.yview)
        scrollbar.pack(side="right", fill="y", padx=(0, 10), pady=10)
        self.report_table.config(yscrollcommand=scrollbar.set)

    def _create_summary(self):
        """Create summary section"""
        summary_frame = tk.Frame(self.win, bg=CARD_BG)
        summary_frame.pack(pady=10, padx=20, fill="x")

        self.summary_label = tk.Label(summary_frame,
                                      text="Total Sales: ₱0.00 | Orders: 0",
                                      bg=CARD_BG, fg=SECONDARY,
                                      font=("Poppins", 12, "bold"))
        self.summary_label.pack(pady=10)

    def _load_reports(self, filter_type="All Orders", custom_date=None):
        """Load sales reports from database"""
        try:
            orders = OrderManager.get_orders_by_filter(filter_type, custom_date)

            # Clear table
            for item in self.report_table.get_children():
                self.report_table.delete(item)

            total_sales = 0
            order_count = 0

            # Populate table
            for order in orders:
                order_id = order[0]
                order_date = order[1].strftime("%Y-%m-%d %H:%M:%S")
                total_amount = float(order[2])

                # Get order items summary
                items_str = OrderManager.get_order_items_summary(order_id)

                self.report_table.insert("", "end", values=(
                    order_id,
                    order_date,
                    items_str,
                    f"₱{total_amount:,.2f}"
                ))

                total_sales += total_amount
                order_count += 1

            # Update summary
            self.summary_label.config(
                text=f"Total Sales: ₱{total_sales:,.2f} | Orders: {order_count}"
            )

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load reports: {e}")

    def _apply_filter(self):
        """Apply selected filter"""
        filter_type = self.filter_combo.get()
        custom_date = self.date_entry.get().strip()

        if custom_date:
            try:
                datetime.strptime(custom_date, "%Y-%m-%d")
                self._load_reports(custom_date=custom_date)
            except ValueError:
                messagebox.showerror("Error", "Invalid date format! Use YYYY-MM-DD")
        else:
            self._load_reports(filter_type)

    def _export_csv(self):
        """Export report to CSV file"""
        if not self.report_table.get_children():
            messagebox.showwarning("Warning", "No data to export!")
            return

        try:
            filename = f"sales_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)

                # Write headers
                writer.writerow(["Order ID", "Date", "Items", "Total (₱)"])

                # Write data
                for item in self.report_table.get_children():
                    values = self.report_table.item(item)['values']
                    writer.writerow(values)

            messagebox.showinfo("Success", f"Report exported to {filename}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to export: {e}")

    def _view_order_details(self):
        """View detailed information about selected order"""
        selection = self.report_table.selection()
        if not selection:
            messagebox.showwarning("Warning",
                                   "Please select an order to view details!")
            return

        item = self.report_table.item(selection[0])
        order_id = item["values"][0]

        # Create details window
        detail_win = tk.Toplevel(self.win)
        detail_win.title(f"Order Details - #{order_id}")
        detail_win.geometry("500x400")
        detail_win.config(bg=BACKGROUND)
        detail_win.resizable(False, False)

        tk.Label(detail_win, text=f"Order #{order_id} - Details",
                 bg=SECONDARY, fg=WHITE, font=("Poppins", 12, "bold"),
                 width=50, pady=10).pack(pady=10)

        # Details table
        detail_frame = tk.Frame(detail_win, bg=CARD_BG)
        detail_frame.pack(pady=10, padx=20, fill="both", expand=True)

        detail_cols = ("Product", "Unit Price", "Quantity", "Subtotal")
        detail_table = ttk.Treeview(detail_frame, columns=detail_cols,
                                    show="headings", height=12)

        for col in detail_cols:
            detail_table.heading(col, text=col)
            detail_table.column(col, width=120, anchor="center")

        detail_table.pack(padx=10, pady=10)

        # Load order details
        items = OrderManager.get_order_items(order_id)

        for item in items:
            detail_table.insert("", "end", values=(
                item[0],
                f"₱{item[1]:,.2f}",
                item[2],
                f"₱{item[3]:,.2f}"
            ))