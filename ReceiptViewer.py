import tkinter as tk
from tkinter import messagebox
from CoffeeShopDB import ReceiptManager, OrderManager
from datetime import datetime
from Config import *


class ReceiptViewer:
    """Receipt Viewer and Printer"""

    @staticmethod
    def show_receipt(receipt_number_or_order_id, is_order_id=False):
        """Display receipt in a popup window"""

        if is_order_id:
            # Get receipt by order ID
            receipt_data = ReceiptManager.get_receipt_by_order(receipt_number_or_order_id)
            if not receipt_data:
                messagebox.showerror("Error", "Receipt not found for this order!")
                return
            receipt_number = receipt_data[1]  # ReceiptNumber is at index 1
        else:
            receipt_number = receipt_number_or_order_id

        # Get complete receipt with items
        receipt_info = ReceiptManager.get_receipt_with_items(receipt_number)

        if not receipt_info:
            messagebox.showerror("Error", "Receipt not found!")
            return

        receipt = receipt_info['receipt']
        items = receipt_info['items']

        # Create receipt window
        receipt_win = tk.Toplevel()
        receipt_win.title(f"Receipt - {receipt_number}")
        receipt_win.geometry("450x650")
        receipt_win.config(bg="white")
        receipt_win.resizable(False, False)

        # Create scrollable frame
        canvas = tk.Canvas(receipt_win, bg="white", highlightthickness=0)
        scrollbar = tk.Scrollbar(receipt_win, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="white")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Build receipt content
        ReceiptViewer._build_receipt_content(scrollable_frame, receipt, items)

        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y")

        # Print button
        print_btn = tk.Button(
            receipt_win,
            text="🖨️ Print Receipt",
            bg=BUTTON_BROWN,
            fg=WHITE,
            font=("Poppins", 10, "bold"),
            command=lambda: ReceiptViewer._print_receipt(receipt[0], receipt_number)
        )
        print_btn.pack(pady=10)

    @staticmethod
    def _build_receipt_content(frame, receipt, items):
        """Build the receipt content display"""

        # Unpack receipt data - FIXED: Match your actual table structure (9 columns)
        (receipt_id, order_id, receipt_number, receipt_date,
         payment_method, amount_paid, amount_change, subtotal, total_amount) = receipt

        # Header
        tk.Label(
            frame,
            text="═" * 50,
            font=("Courier", 10),
            bg="white"
        ).pack()

        tk.Label(
            frame,
            text="MAISON KOFI",
            font=("Arial Black", 18, "bold"),
            bg="white",
            fg=SECONDARY
        ).pack(pady=5)

        tk.Label(
            frame,
            text="Coffee Shop System",
            font=("Arial", 10),
            bg="white"
        ).pack()

        tk.Label(
            frame,
            text="Thank you for your purchase!",
            font=("Arial", 9, "italic"),
            bg="white"
        ).pack(pady=5)

        tk.Label(
            frame,
            text="═" * 50,
            font=("Courier", 10),
            bg="white"
        ).pack(pady=5)

        # Receipt Info
        info_frame = tk.Frame(frame, bg="white")
        info_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            info_frame,
            text=f"Receipt No: {receipt_number}",
            font=("Courier", 10, "bold"),
            bg="white",
            anchor="w"
        ).pack(fill="x")

        tk.Label(
            info_frame,
            text=f"Date: {receipt_date.strftime('%Y-%m-%d %H:%M:%S')}",
            font=("Courier", 10),
            bg="white",
            anchor="w"
        ).pack(fill="x")

        tk.Label(
            info_frame,
            text=f"Payment: {payment_method}",
            font=("Courier", 10),
            bg="white",
            anchor="w"
        ).pack(fill="x")

        tk.Label(
            frame,
            text="─" * 50,
            font=("Courier", 10),
            bg="white"
        ).pack(pady=5)

        # Items Header
        items_header = tk.Frame(frame, bg="white")
        items_header.pack(fill="x", padx=20)

        tk.Label(
            items_header,
            text="Item",
            font=("Courier", 10, "bold"),
            bg="white",
            width=20,
            anchor="w"
        ).grid(row=0, column=0)

        tk.Label(
            items_header,
            text="Qty",
            font=("Courier", 10, "bold"),
            bg="white",
            width=5,
            anchor="center"
        ).grid(row=0, column=1)

        tk.Label(
            items_header,
            text="Price",
            font=("Courier", 10, "bold"),
            bg="white",
            width=8,
            anchor="e"
        ).grid(row=0, column=2)

        tk.Label(
            items_header,
            text="Total",
            font=("Courier", 10, "bold"),
            bg="white",
            width=10,
            anchor="e"
        ).grid(row=0, column=3)

        tk.Label(
            frame,
            text="─" * 50,
            font=("Courier", 10),
            bg="white"
        ).pack()

        # Items List
        for item in items:
            product_name, quantity, unit_price, item_total = item

            item_frame = tk.Frame(frame, bg="white")
            item_frame.pack(fill="x", padx=20, pady=2)

            tk.Label(
                item_frame,
                text=product_name[:20],
                font=("Courier", 10),
                bg="white",
                width=20,
                anchor="w"
            ).grid(row=0, column=0)

            tk.Label(
                item_frame,
                text=str(quantity),
                font=("Courier", 10),
                bg="white",
                width=5,
                anchor="center"
            ).grid(row=0, column=1)

            tk.Label(
                item_frame,
                text=f"₱{unit_price:.2f}",
                font=("Courier", 10),
                bg="white",
                width=8,
                anchor="e"
            ).grid(row=0, column=2)

            tk.Label(
                item_frame,
                text=f"₱{item_total:.2f}",
                font=("Courier", 10),
                bg="white",
                width=10,
                anchor="e"
            ).grid(row=0, column=3)

        tk.Label(
            frame,
            text="─" * 50,
            font=("Courier", 10),
            bg="white"
        ).pack(pady=5)

        # Totals
        totals_frame = tk.Frame(frame, bg="white")
        totals_frame.pack(fill="x", padx=20, pady=5)

        tk.Label(
            totals_frame,
            text="Subtotal:",
            font=("Courier", 11),
            bg="white",
            anchor="e"
        ).grid(row=0, column=0, sticky="e", padx=5)

        tk.Label(
            totals_frame,
            text=f"₱{subtotal:.2f}",
            font=("Courier", 11),
            bg="white",
            anchor="e"
        ).grid(row=0, column=1, sticky="e")

        totals_frame.grid_columnconfigure(0, weight=1)

        tk.Label(
            frame,
            text="═" * 50,
            font=("Courier", 10),
            bg="white"
        ).pack()

        # Grand Total
        total_frame = tk.Frame(frame, bg="white")
        total_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            total_frame,
            text="TOTAL:",
            font=("Courier", 14, "bold"),
            bg="white",
            anchor="e"
        ).grid(row=0, column=0, sticky="e", padx=5)

        tk.Label(
            total_frame,
            text=f"₱{total_amount:.2f}",
            font=("Courier", 14, "bold"),
            bg="white",
            anchor="e",
            fg=SECONDARY
        ).grid(row=0, column=1, sticky="e")

        total_frame.grid_columnconfigure(0, weight=1)

        # Payment Info
        payment_frame = tk.Frame(frame, bg="white")
        payment_frame.pack(fill="x", padx=20, pady=5)

        tk.Label(
            payment_frame,
            text="Amount Paid:",
            font=("Courier", 11),
            bg="white",
            anchor="e"
        ).grid(row=0, column=0, sticky="e", padx=5)

        tk.Label(
            payment_frame,
            text=f"₱{amount_paid:.2f}",
            font=("Courier", 11),
            bg="white",
            anchor="e"
        ).grid(row=0, column=1, sticky="e")

        tk.Label(
            payment_frame,
            text="Change:",
            font=("Courier", 11),
            bg="white",
            anchor="e"
        ).grid(row=1, column=0, sticky="e", padx=5)

        tk.Label(
            payment_frame,
            text=f"₱{amount_change:.2f}",
            font=("Courier", 11),
            bg="white",
            anchor="e"
        ).grid(row=1, column=1, sticky="e")

        payment_frame.grid_columnconfigure(0, weight=1)

        # Footer
        tk.Label(
            frame,
            text="═" * 50,
            font=("Courier", 10),
            bg="white"
        ).pack(pady=10)

        tk.Label(
            frame,
            text="Please come again!",
            font=("Arial", 10, "italic"),
            bg="white"
        ).pack(pady=5)

        tk.Label(
            frame,
            text="www.maisonkofi.com",
            font=("Arial", 8),
            bg="white",
            fg="gray"
        ).pack()


    @staticmethod
    def _print_receipt(receipt_id, receipt_number):
        """Mark receipt as printed and show confirmation"""
        success = ReceiptManager.mark_receipt_printed(receipt_id)

        if success:
            messagebox.showinfo(
                "Print Receipt",
                f"Receipt {receipt_number} has been sent to printer!\n\n"
                "(In a real system, this would trigger actual printing)"
            )
        else:
            messagebox.showerror("Error", "Failed to mark receipt as printed!")


# Standalone function to quickly view receipt
def view_receipt(receipt_number):
    """Quickly view a receipt by number"""
    ReceiptViewer.show_receipt(receipt_number, is_order_id=False)


def view_receipt_by_order(order_id):
    """Quickly view a receipt by order ID"""
    ReceiptViewer.show_receipt(order_id, is_order_id=True)