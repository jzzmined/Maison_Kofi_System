import mysql.connector
from mysql.connector import Error
from tkinter import messagebox


class DatabaseConnection:
    """Database connection handler for Coffee Shop System"""

    # Database configuration
    DB_CONFIG = {
        'host': 'localhost',
        'port': 3306,
        'database': 'CoffeeShopSys_DB',
        'user': 'root',
        'password': ''
    }

    @staticmethod
    def create_connection():
        """
        Creates and returns a MySQL database connection
        Returns None if connection fails
        """
        try:
            connection = mysql.connector.connect(**DatabaseConnection.DB_CONFIG)

            if connection.is_connected():
                return connection
            else:
                messagebox.showerror("Database Error", "Failed to connect to database")
                return None

        except Error as e:
            messagebox.showerror("Database Error", f"Error connecting to MySQL: {e}")
            return None

    @staticmethod
    def close_connection(connection):
        """
        Closes the database connection safely
        """
        try:
            if connection and connection.is_connected():
                connection.close()
        except Error as e:
            print(f"Error closing connection: {e}")

    @staticmethod
    def test_connection():
        """
        Tests the database connection
        Returns True if successful, False otherwise
        """
        connection = DatabaseConnection.create_connection()
        if connection:
            messagebox.showinfo("Success", "Connected to database successfully!")
            DatabaseConnection.close_connection(connection)
            return True
        else:
            messagebox.showerror("Error", "Failed to connect to database!")
            return False


class ProductManager:
    """Handles all product-related database operations"""

    @staticmethod
    def get_all_products():
        """Fetch all products with category information"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT 
                    p.ProductsID,
                    p.ProductName,
                    c.CategoryName,
                    p.ProductPrice,
                    p.ProductStock
                FROM Products p
                JOIN Categories c ON p.CategoriesID = c.CategoriesID
                ORDER BY p.ProductName
            """)

            products = cursor.fetchall()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return products

        except Error as e:
            messagebox.showerror("Error", f"Failed to load products: {e}")
            DatabaseConnection.close_connection(connection)
            return []

    @staticmethod
    def add_product(product_name, category_name, price, stock):
        """Add a new product to the database"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return False

        try:
            cursor = connection.cursor()

            # Check if product already exists
            cursor.execute("SELECT ProductsID FROM Products WHERE ProductName = %s",
                           (product_name,))
            if cursor.fetchone():
                messagebox.showerror("Error", "Product with this name already exists!")
                cursor.close()
                DatabaseConnection.close_connection(connection)
                return False

            # Get or create category
            category_id = CategoryManager.get_or_create_category(cursor, category_name)

            # Insert product
            cursor.execute("""
                INSERT INTO Products (ProductName, ProductPrice, ProductStock, CategoriesID)
                VALUES (%s, %s, %s, %s)
            """, (product_name, price, stock, category_id))

            connection.commit()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return True

        except Error as e:
            messagebox.showerror("Error", f"Failed to add product: {e}")
            if connection:
                connection.rollback()
                DatabaseConnection.close_connection(connection)
            return False

    @staticmethod
    def update_product(original_name, new_name, category_name, price, stock):
        """Update an existing product"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return False

        try:
            cursor = connection.cursor()

            # Check if new name already exists (if name changed)
            if original_name != new_name:
                cursor.execute("SELECT ProductsID FROM Products WHERE ProductName = %s",
                               (new_name,))
                if cursor.fetchone():
                    messagebox.showerror("Error", "A product with this name already exists!")
                    cursor.close()
                    DatabaseConnection.close_connection(connection)
                    return False

            # Get or create category
            category_id = CategoryManager.get_or_create_category(cursor, category_name)

            # Update product
            cursor.execute("""
                UPDATE Products 
                SET ProductName=%s, ProductPrice=%s, ProductStock=%s, CategoriesID=%s 
                WHERE ProductName=%s
            """, (new_name, price, stock, category_id, original_name))

            connection.commit()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return True

        except Error as e:
            messagebox.showerror("Error", f"Failed to update product: {e}")
            if connection:
                connection.rollback()
                DatabaseConnection.close_connection(connection)
            return False

    @staticmethod
    def delete_product(product_name):
        """Delete a product from the database"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return False

        try:
            cursor = connection.cursor()

            # Check if product exists in orders
            cursor.execute("""
                SELECT COUNT(*) FROM OrderItems oi
                JOIN Products p ON oi.ProductsID = p.ProductsID
                WHERE p.ProductName = %s
            """, (product_name,))

            count = cursor.fetchone()[0]
            if count > 0:
                messagebox.showwarning("Warning",
                                       f"This product appears in {count} order(s). Deletion may affect order history.")

            cursor.execute("DELETE FROM Products WHERE ProductName=%s", (product_name,))

            connection.commit()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return True

        except Error as e:
            messagebox.showerror("Error", f"Failed to delete product: {e}")
            if connection:
                connection.rollback()
                DatabaseConnection.close_connection(connection)
            return False

    @staticmethod
    def get_product_by_name(product_name):
        """Get product details by name"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return None

        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT ProductsID, ProductName, ProductPrice, ProductStock 
                FROM Products 
                WHERE ProductName = %s
            """, (product_name,))

            product = cursor.fetchone()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return product

        except Error as e:
            messagebox.showerror("Error", f"Failed to fetch product: {e}")
            DatabaseConnection.close_connection(connection)
            return None

    @staticmethod
    def update_stock(products_id, product_quantity_change):
        """Update product stock (used after orders)"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return False

        try:
            cursor = connection.cursor()
            cursor.execute("""
                UPDATE Products 
                SET ProductStock = ProductStock - %s 
                WHERE ProductsID = %s
            """, (product_quantity_change, products_id))

            connection.commit()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return True

        except Error as e:
            messagebox.showerror("Error", f"Failed to update stock: {e}")
            if connection:
                connection.rollback()
                DatabaseConnection.close_connection(connection)
            return False


class CategoryManager:
    """Handles category-related database operations"""

    @staticmethod
    def get_or_create_category(cursor, category_name):
        """Get category ID or create new category if it doesn't exist"""
        try:
            # Check if category exists
            cursor.execute("SELECT CategoriesID FROM Categories WHERE CategoryName = %s",
                           (category_name,))
            result = cursor.fetchone()

            if result:
                return result[0]
            else:
                # Create new category
                cursor.execute("INSERT INTO Categories (CategoryName) VALUES (%s)",
                               (category_name,))
                return cursor.lastrowid

        except Error as e:
            raise e

    @staticmethod
    def get_all_categories():
        """Fetch all categories"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute("SELECT CategoriesID, CategoryName FROM Categories ORDER BY CategoryName")

            categories = cursor.fetchall()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return categories

        except Error as e:
            messagebox.showerror("Error", f"Failed to load categories: {e}")
            DatabaseConnection.close_connection(connection)
            return []


class OrderManager:
    """Handles order-related database operations"""

    @staticmethod
    def create_order(order_date, total_amount, order_items):
        """
        Create a new order with items - FULLY DYNAMIC
        order_items: list of tuples (product_name, quantity, unit_price)
        Returns: order_id if successful, None otherwise
        """
        connection = DatabaseConnection.create_connection()
        if not connection:
            return None

        try:
            cursor = connection.cursor()

            # Start transaction
            connection.start_transaction()

            # Insert order
            cursor.execute("""
                INSERT INTO Orders (OrderDate, TotalAmount) 
                VALUES (%s, %s)
            """, (order_date, total_amount))

            order_id = cursor.lastrowid

            # Insert order items and update stock
            for product_name, product_quantity, unit_price in order_items:
                # Get product ID
                cursor.execute("SELECT ProductsID, ProductStock FROM Products WHERE ProductName=%s",
                               (product_name,))
                result = cursor.fetchone()

                if not result:
                    raise Exception(f"Product '{product_name}' not found")

                product_id, current_stock = result

                # Check if enough stock
                if current_stock < product_quantity:
                    raise Exception(f"Insufficient stock for '{product_name}'. Available: {current_stock}")

                # Insert order item
                cursor.execute("""
                    INSERT INTO OrderItems (OrdersID, ProductsID, Quantity, UnitPrice)
                    VALUES (%s, %s, %s, %s)
                """, (order_id, product_id, product_quantity, unit_price))

                # Update stock
                cursor.execute("""
                    UPDATE Products 
                    SET ProductStock = ProductStock - %s 
                    WHERE ProductsID = %s
                """, (product_quantity, product_id))

            # Commit transaction
            connection.commit()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return order_id

        except Exception as e:
            messagebox.showerror("Error", f"Failed to process order: {e}")
            if connection:
                connection.rollback()
                DatabaseConnection.close_connection(connection)
            return None

    @staticmethod
    def create_order_with_receipt(order_date, total_amount, order_items,
                                  payment_method="Cash",
                                  amount_paid=0):
        """
        Create order and generate receipt automatically
        Returns: tuple (order_id, receipt_id, receipt_number) if successful, None otherwise
        """
        connection = DatabaseConnection.create_connection()
        if not connection:
            return None

        try:
            cursor = connection.cursor()
            connection.start_transaction()

            # 1. Insert order
            cursor.execute("""
                INSERT INTO Orders (OrderDate, TotalAmount) 
                VALUES (%s, %s)
            """, (order_date, total_amount))
            order_id = cursor.lastrowid

            # 2. Insert order items and update stock
            for product_name, product_quantity, unit_price in order_items:
                cursor.execute("SELECT ProductsID, ProductStock FROM Products WHERE ProductName=%s",
                               (product_name,))
                result = cursor.fetchone()

                if not result:
                    raise Exception(f"Product '{product_name}' not found")

                product_id, current_stock = result

                if current_stock < product_quantity:
                    raise Exception(f"Insufficient stock for '{product_name}'. Available: {current_stock}")

                cursor.execute("""
                    INSERT INTO OrderItems (OrdersID, ProductsID, Quantity, UnitPrice)
                    VALUES (%s, %s, %s, %s)
                """, (order_id, product_id, product_quantity, unit_price))

                cursor.execute("""
                    UPDATE Products 
                    SET ProductStock = ProductStock - %s 
                    WHERE ProductsID = %s
                """, (product_quantity, product_id))

            # 3. Generate receipt number
            cursor.execute("SELECT GenerateReceiptNumber()")
            receipt_number = cursor.fetchone()[0]

            # 4. Calculate amounts
            subtotal = total_amount
            amount_change = amount_paid - total_amount if amount_paid >= total_amount else 0

            # 5. Insert receipt - FIXED: Match your actual table structure
            cursor.execute("""
                INSERT INTO Receipts (
                    OrdersID, ReceiptNumber, ReceiptDate, PaymentMethod, 
                    AmountPaid, AmountChange, Subtotal, TotalAmount
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (order_id, receipt_number, order_date, payment_method,
                  amount_paid, amount_change, subtotal, total_amount))

            receipt_id = cursor.lastrowid

            connection.commit()
            cursor.close()
            DatabaseConnection.close_connection(connection)

            return (order_id, receipt_id, receipt_number)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to process order: {e}")
            if connection:
                connection.rollback()
                DatabaseConnection.close_connection(connection)
            return None

    @staticmethod
    def get_all_orders():
        """Fetch all orders"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT OrdersID, OrderDate, TotalAmount
                FROM Orders
                ORDER BY OrderDate DESC
            """)

            orders = cursor.fetchall()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return orders

        except Error as e:
            messagebox.showerror("Error", f"Failed to load orders: {e}")
            DatabaseConnection.close_connection(connection)
            return []

    @staticmethod
    def get_orders_by_filter(filter_type, custom_date=None):
        """Get orders based on filter criteria"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor()

            # Build query based on filter
            if filter_type == "Today":
                query = """
                    SELECT OrdersID, OrderDate, TotalAmount
                    FROM Orders
                    WHERE DATE(OrderDate) = CURDATE()
                    ORDER BY OrderDate DESC
                """
                cursor.execute(query)

            elif filter_type == "This Week":
                query = """
                    SELECT OrdersID, OrderDate, TotalAmount
                    FROM Orders
                    WHERE YEARWEEK(OrderDate, 1) = YEARWEEK(CURDATE(), 1)
                    ORDER BY OrderDate DESC
                """
                cursor.execute(query)

            elif filter_type == "This Month":
                query = """
                    SELECT OrdersID, OrderDate, TotalAmount
                    FROM Orders
                    WHERE YEAR(OrderDate) = YEAR(CURDATE()) 
                    AND MONTH(OrderDate) = MONTH(CURDATE())
                    ORDER BY OrderDate DESC
                """
                cursor.execute(query)

            elif custom_date:
                query = """
                    SELECT OrdersID, OrderDate, TotalAmount
                    FROM Orders
                    WHERE DATE(OrderDate) = %s
                    ORDER BY OrderDate DESC
                """
                cursor.execute(query, (custom_date,))

            else:  # All Orders
                query = """
                    SELECT OrdersID, OrderDate, TotalAmount
                    FROM Orders
                    ORDER BY OrderDate DESC
                """
                cursor.execute(query)

            orders = cursor.fetchall()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return orders

        except Error as e:
            messagebox.showerror("Error", f"Failed to load orders: {e}")
            DatabaseConnection.close_connection(connection)
            return []

    @staticmethod
    def get_order_items(order_id):
        """Get all items for a specific order"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT 
                    p.ProductName, 
                    oi.UnitPrice, 
                    oi.Quantity,
                    (oi.UnitPrice * oi.Quantity) as Subtotal
                FROM OrderItems oi
                JOIN Products p ON oi.ProductsID = p.ProductsID
                WHERE oi.OrdersID = %s
            """, (order_id,))

            items = cursor.fetchall()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return items

        except Error as e:
            messagebox.showerror("Error", f"Failed to load order items: {e}")
            DatabaseConnection.close_connection(connection)
            return []

    @staticmethod
    def get_order_items_summary(order_id):
        """Get order items as a formatted string"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return ""

        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT p.ProductName, oi.Quantity
                FROM OrderItems oi
                JOIN Products p ON oi.ProductsID = p.ProductsID
                WHERE oi.OrdersID = %s
            """, (order_id,))

            items = cursor.fetchall()
            cursor.close()
            DatabaseConnection.close_connection(connection)

            # Format as string
            items_str = ", ".join([f"{item[0]} ×{item[1]}" for item in items])
            return items_str

        except Error as e:
            DatabaseConnection.close_connection(connection)
            return ""


class ReceiptManager:
    """Handles receipt-related database operations"""

    @staticmethod
    def get_receipt_by_order(order_id):
        """Get receipt details for a specific order"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return None

        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT 
                    r.ReceiptID,
                    r.ReceiptNumber,
                    r.ReceiptDate,
                    r.PaymentMethod,
                    r.AmountPaid,
                    r.AmountChange,
                    r.Subtotal,
                    r.TotalAmount
                FROM Receipts r
                WHERE r.OrdersID = %s
            """, (order_id,))

            receipt = cursor.fetchone()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return receipt

        except Error as e:
            messagebox.showerror("Error", f"Failed to load receipt: {e}")
            DatabaseConnection.close_connection(connection)
            return None

    @staticmethod
    def get_receipt_by_number(receipt_number):
        """Get receipt details by receipt number"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return None

        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT 
                    r.ReceiptID,
                    r.OrdersID,
                    r.ReceiptNumber,
                    r.ReceiptDate,
                    r.PaymentMethod,
                    r.AmountPaid,
                    r.AmountChange,
                    r.Subtotal,
                    r.TotalAmount
                FROM Receipts r
                WHERE r.ReceiptNumber = %s
            """, (receipt_number,))

            receipt = cursor.fetchone()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return receipt

        except Error as e:
            messagebox.showerror("Error", f"Failed to load receipt: {e}")
            DatabaseConnection.close_connection(connection)
            return None

    @staticmethod
    def get_all_receipts():
        """Fetch all receipts"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return []

        try:
            cursor = connection.cursor()
            cursor.execute("""
                SELECT 
                    ReceiptID,
                    ReceiptNumber,
                    ReceiptDate,
                    PaymentMethod,
                    TotalAmount
                FROM Receipts
                ORDER BY ReceiptDate DESC
            """)

            receipts = cursor.fetchall()
            cursor.close()
            DatabaseConnection.close_connection(connection)
            return receipts

        except Error as e:
            messagebox.showerror("Error", f"Failed to load receipts: {e}")
            DatabaseConnection.close_connection(connection)
            return []

    @staticmethod
    def mark_receipt_printed(receipt_id):
        """Mark a receipt as printed - Note: Your table doesn't have PrintedAt column"""
        # Since your table doesn't have PrintedAt column, we'll just return True
        # You can add this column later if needed
        return True

    @staticmethod
    def get_receipt_with_items(receipt_number):
        """Get complete receipt information including all items"""
        connection = DatabaseConnection.create_connection()
        if not connection:
            return None

        try:
            cursor = connection.cursor()

            # Get receipt details
            cursor.execute("""
                SELECT 
                    r.ReceiptID,
                    r.OrdersID,
                    r.ReceiptNumber,
                    r.ReceiptDate,
                    r.PaymentMethod,
                    r.AmountPaid,
                    r.AmountChange,
                    r.Subtotal,
                    r.TotalAmount
                FROM Receipts r
                WHERE r.ReceiptNumber = %s
            """, (receipt_number,))

            receipt = cursor.fetchone()

            if not receipt:
                return None

            # Get order items
            order_id = receipt[1]
            cursor.execute("""
                SELECT 
                    p.ProductName,
                    oi.Quantity,
                    oi.UnitPrice,
                    (oi.Quantity * oi.UnitPrice) as Subtotal
                FROM OrderItems oi
                JOIN Products p ON oi.ProductsID = p.ProductsID
                WHERE oi.OrdersID = %s
            """, (order_id,))

            items = cursor.fetchall()

            cursor.close()
            DatabaseConnection.close_connection(connection)

            return {
                'receipt': receipt,
                'items': items
            }

        except Error as e:
            messagebox.showerror("Error", f"Failed to load receipt details: {e}")
            DatabaseConnection.close_connection(connection)
            return None