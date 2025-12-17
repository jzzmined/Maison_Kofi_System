import mysql.connector
from mysql.connector import Error
from datetime import datetime, date, timedelta


class Database:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                print(f"✅ Connected to MySQL database: {self.database}")
                self.initialize_products_table()  # Initialize products table
                return True
        except Error as e:
            print(f"❌ Error connecting to MySQL: {e}")
            return False

    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("✅ Database connection closed")

    def initialize_products_table(self):
        """Initialize products table with stock column if it doesn't exist"""
        try:
            cursor = self.connection.cursor()

            # Check if stock column exists, if not add it
            cursor.execute("""
                SELECT COUNT(*) 
                FROM INFORMATION_SCHEMA.COLUMNS 
                WHERE TABLE_SCHEMA = %s 
                AND TABLE_NAME = 'products' 
                AND COLUMN_NAME = 'stock_quantity'
            """, (self.database,))

            result = cursor.fetchone()

            if result[0] == 0:
                # Add stock column if it doesn't exist
                cursor.execute("ALTER TABLE products ADD COLUMN stock_quantity INT DEFAULT 0")
                self.connection.commit()
                print("✅ Added 'stock_quantity' column to products table")

            cursor.close()

        except Error as e:
            print(f"❌ Error initializing products table: {e}")

    def log_stock_movement(self, product_id, movement_type, quantity, previous_stock,
                           new_stock, reference_type=None, reference_id=None,
                           notes=None, cashier=None):
        """Log all stock movements for audit trail"""
        try:
            cursor = self.connection.cursor()

            full_notes = notes or ""
            if cashier:
                full_notes = f"[{cashier}] {full_notes}" if full_notes else f"By: {cashier}"

            cursor.execute("""
                   INSERT INTO stock_movements 
                   (product_id, movement_type, quantity, previous_stock, new_stock, 
                    reference_type, reference_id, notes)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
               """, (product_id, movement_type, quantity, previous_stock, new_stock,
                     reference_type, reference_id, full_notes))

            self.connection.commit()
            movement_id = cursor.lastrowid
            cursor.close()

            print(f"✅ Stock movement logged: {movement_type} - Product ID {product_id}, Qty: {quantity}")
            return movement_id

        except Error as e:
            print(f"❌ Error logging stock movement: {e}")
            return None

    def add_stock(self, product_id, quantity, cashier=None, notes=None):
        """Add stock to a product and log the movement"""
        try:
            cursor = self.connection.cursor(dictionary=True)

            cursor.execute("SELECT stock_quantity, name FROM products WHERE product_id = %s", (product_id,))
            result = cursor.fetchone()

            if not result:
                cursor.close()
                return (False, 0, "Product not found")

            current_stock = result['stock_quantity'] if result['stock_quantity'] is not None else 0
            product_name = result['name']
            new_stock = current_stock + quantity

            cursor.execute(
                "UPDATE products SET stock_quantity = %s WHERE product_id = %s",
                (new_stock, product_id)
            )

            self.connection.commit()
            cursor.close()

            # Log the movement
            log_notes = notes or f"Added {quantity} units to {product_name}"
            self.log_stock_movement(
                product_id=product_id,
                movement_type='IN',
                quantity=quantity,
                previous_stock=current_stock,
                new_stock=new_stock,
                reference_type='RESTOCK',
                notes=log_notes,
                cashier=cashier
            )

            return (True, new_stock, f"Successfully added {quantity} units. New stock: {new_stock}")

        except Error as e:
            print(f"❌ Error adding stock: {e}")
            return (False, 0, f"Database error: {e}")

    def get_product_stock_history(self, product_id, limit=100):
        """Get stock movement history for a specific product"""
        try:
            cursor = self.connection.cursor(dictionary=True)

            query = """
                   SELECT 
                       sm.*,
                       p.name as product_name,
                       p.price as product_price
                   FROM stock_movements sm
                   JOIN products p ON sm.product_id = p.product_id
                   WHERE sm.product_id = %s
                   ORDER BY sm.created_at DESC
                   LIMIT %s
               """

            cursor.execute(query, (product_id, limit))
            movements = cursor.fetchall()
            cursor.close()

            return movements

        except Error as e:
            print(f"❌ Error retrieving stock movements: {e}")
            return []

    def get_all_products(self, category=None):
        """Get all products, optionally filtered by category"""
        try:
            cursor = self.connection.cursor(dictionary=True)

            if category:
                query = "SELECT * FROM products WHERE category = %s ORDER BY name"
                cursor.execute(query, (category,))
            else:
                query = "SELECT * FROM products ORDER BY category, name"
                cursor.execute(query)

            products = cursor.fetchall()
            cursor.close()
            return products

        except Error as e:
            print(f"❌ Error fetching products: {e}")
            return []

    def get_products_by_category(self, category):
        """Get all active products for a specific category from database"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT 
                    product_id,
                    name,
                    category,
                    price,
                    image_filename as img,
                    stock_quantity
                FROM products 
                WHERE category = %s AND is_active = 1
                ORDER BY name
            """
            cursor.execute(query, (category,))
            products = cursor.fetchall()
            cursor.close()

            print(f"✅ Loaded {len(products)} products from category '{category}'")
            return products

        except Error as e:
            print(f"❌ Error loading products: {e}")
            return []

    def search_products(self, search_text, category=None):
        """Search products by name in database"""
        try:
            cursor = self.connection.cursor(dictionary=True)

            if category:
                query = """
                    SELECT 
                        product_id,
                        name,
                        category,
                        price,
                        image_filename as img,
                        stock_quantity
                    FROM products 
                    WHERE is_active = 1 
                      AND category = %s
                      AND name LIKE %s
                    ORDER BY name
                """
                cursor.execute(query, (category, f"%{search_text}%"))
            else:
                query = """
                    SELECT 
                        product_id,
                        name,
                        category,
                        price,
                        image_filename as img,
                        stock_quantity
                    FROM products 
                    WHERE is_active = 1 
                      AND name LIKE %s
                    ORDER BY category, name
                """
                cursor.execute(query, (f"%{search_text}%",))

            products = cursor.fetchall()
            cursor.close()
            return products

        except Error as e:
            print(f"❌ Error searching products: {e}")
            return []

    def get_product_by_name(self, product_name):
        """Get specific product by name"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = "SELECT * FROM products WHERE name = %s"
            cursor.execute(query, (product_name,))
            product = cursor.fetchone()
            cursor.close()
            return product
        except Error as e:
            print(f"❌ Error fetching product: {e}")
            return None

    # def create_order(self, cart, discount, cashier=None):
    #     try:
    #         cursor = self.connection.cursor(dictionary=True)
    #
    #         # Calculate totals - ENSURE ALL ARE FLOAT
    #         subtotal = 0.0
    #         for item in cart.values():
    #             subtotal += float(item["price"]) * int(item["qty"])
    #
    #         discount_amount = float(subtotal) * (float(discount) / 100.0)
    #         total = float(subtotal) - float(discount_amount)
    #
    #         # Check stock availability first
    #         for product_name, item in cart.items():
    #             cursor.execute(
    #                 "SELECT stock_quantity FROM products WHERE name = %s",
    #                 (product_name,)
    #             )
    #             result = cursor.fetchone()
    #
    #             if not result:
    #                 raise ValueError(f"Product '{product_name}' not found in database")
    #
    #             available_stock = int(result[0])
    #             requested_qty = int(item["qty"])
    #
    #             if available_stock < requested_qty:
    #                 raise ValueError(
    #                     f"Insufficient stock for '{product_name}'. "
    #                     f"Available: {available_stock}, Requested: {requested_qty}"
    #                 )
    #
    #         # Create order - USE FLOAT VALUES
    #         order_query = """
    #             INSERT INTO orders (order_date, discount_percent, total_amount)
    #             VALUES (NOW(), %s, %s)
    #         """
    #         cursor.execute(order_query, (
    #             float(discount),
    #             float(total)
    #         ))
    #         order_id = cursor.lastrowid
    #
    #         # Add order items and deduct stock
    #         for product_name, item in cart.items():
    #             # Get product_id
    #             cursor.execute(
    #                 "SELECT product_id FROM products WHERE name = %s",
    #                 (product_name,)
    #             )
    #             product_id = cursor.fetchone()[0]
    #
    #             # Insert order item
    #             item_query = """
    #                 INSERT INTO order_items (order_id, product_id, quantity, unit_price)
    #                 VALUES (%s, %s, %s, %s)
    #             """
    #             cursor.execute(item_query, (
    #                 order_id,
    #                 product_id,
    #                 int(item["qty"]),
    #                 float(item["price"])
    #             ))
    #
    #             # Deduct stock
    #             stock_query = """
    #                 UPDATE products
    #                 SET stock_quantity = stock_quantity - %s
    #                 WHERE product_id = %s
    #             """
    #             cursor.execute(stock_query, (int(item["qty"]), product_id))
    #
    #             cursor.execute("SELECT stock_quantity FROM products WHERE product_id = %s", (product_id,))
    #             new_stock = cursor.fetchone()[0]
    #             previous_stock = new_stock + int(item["qty"])
    #
    #             self.log_stock_movement(
    #                 product_id=product_id,
    #                 movement_type='OUT',
    #                 quantity=int(item["qty"]),
    #                 previous_stock=previous_stock,
    #                 new_stock=new_stock,
    #                 reference_type='SALE',
    #                 reference_id=order_id,
    #                 notes=f"Sold {item['qty']} units of {product_name} in Order #{order_id}",
    #             )
    #
    #         self.connection.commit()
    #         cursor.close()
    #
    #         print(f"✅ Order #{order_id} created successfully")
    #         return order_id
    #
    #     except Error as e:
    #         self.connection.rollback()
    #         print(f"❌ Database error creating order: {e}")
    #         raise
    #     except ValueError as e:
    #         print(f"❌ {e}")
    #         raise

    def create_order(self, cart, discount, cashier=None):
        """Create order with improved error handling"""
        try:
            cursor = self.connection.cursor(dictionary=True)

            # Calculate totals - ENSURE ALL ARE FLOAT
            subtotal = 0.0
            for item in cart.values():
                subtotal += float(item["price"]) * int(item["qty"])

            discount_amount = float(subtotal) * (float(discount) / 100.0)
            total = float(subtotal) - float(discount_amount)

            print(f"💰 Order totals: Subtotal={subtotal:.2f}, Discount={discount}%, Total={total:.2f}")

            # Check stock availability first
            for product_name, item in cart.items():
                cursor.execute(
                    "SELECT product_id, stock_quantity FROM products WHERE name = %s",
                    (product_name,)
                )
                result = cursor.fetchone()

                if not result:
                    cursor.close()
                    raise ValueError(f"Product '{product_name}' not found in database")

                product_id = result['product_id']
                available_stock = result.get('stock_quantity')

                # Handle NULL stock
                if available_stock is None:
                    available_stock = 0
                else:
                    available_stock = int(available_stock)

                requested_qty = int(item["qty"])

                if available_stock < requested_qty:
                    cursor.close()
                    raise ValueError(
                        f"Insufficient stock for '{product_name}'. "
                        f"Available: {available_stock}, Requested: {requested_qty}"
                    )

            # Create order
            order_query = """
                INSERT INTO orders (order_date, discount_percent, total_amount)
                VALUES (NOW(), %s, %s)
            """
            cursor.execute(order_query, (float(discount), float(total)))
            order_id = cursor.lastrowid

            if not order_id:
                cursor.close()
                raise ValueError("Failed to create order - no order_id generated")

            print(f"✅ Order #{order_id} record created")

            # Add order items and deduct stock
            for product_name, item in cart.items():
                # Get product info
                cursor.execute(
                    "SELECT product_id, stock_quantity FROM products WHERE name = %s",
                    (product_name,)
                )
                result = cursor.fetchone()
                product_id = result['product_id']
                current_stock = result.get('stock_quantity') or 0

                # Insert order item
                item_query = """
                    INSERT INTO order_items (order_id, product_id, quantity, unit_price)
                    VALUES (%s, %s, %s, %s)
                """
                cursor.execute(item_query, (
                    order_id,
                    product_id,
                    int(item["qty"]),
                    float(item["price"])
                ))

                # Deduct stock
                new_stock = int(current_stock) - int(item["qty"])
                stock_query = """
                    UPDATE products 
                    SET stock_quantity = %s 
                    WHERE product_id = %s
                """
                cursor.execute(stock_query, (new_stock, product_id))

                print(f"  📦 {product_name}: {current_stock} → {new_stock} (-{item['qty']})")

                # Log stock movement
                self.log_stock_movement(
                    product_id=product_id,
                    movement_type='OUT',
                    quantity=int(item["qty"]),
                    previous_stock=int(current_stock),
                    new_stock=new_stock,
                    reference_type='SALE',
                    reference_id=order_id,
                    notes=f"Sold {item['qty']} units in Order #{order_id}",
                    cashier=cashier
                )

            self.connection.commit()
            cursor.close()

            print(f"✅ Order #{order_id} completed successfully")
            return order_id

        except ValueError as ve:
            # Validation errors - rollback and re-raise
            if self.connection:
                self.connection.rollback()
            print(f"❌ Order validation error: {ve}")
            raise

        except Exception as e:
            # Database errors - rollback and re-raise
            if self.connection:
                self.connection.rollback()
            print(f"❌ Database error creating order: {e}")
            import traceback
            traceback.print_exc()
            raise ValueError(f"Database error: {str(e)}")

    def get_all_sales(self):
        """Get all sales with order details"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT 
                    o.order_id as order_number,
                    o.order_date as sale_date,
                    GROUP_CONCAT(
                        CONCAT(p.name, ' (', oi.quantity, 'x)')
                        SEPARATOR ', '
                    ) as items,
                    o.total_amount as total
                FROM orders o
                JOIN order_items oi ON o.order_id = oi.order_id
                JOIN products p ON oi.product_id = p.product_id
                GROUP BY o.order_id
                ORDER BY o.order_date DESC
            """
            cursor.execute(query)
            sales = cursor.fetchall()
            cursor.close()
            return sales
        except Error as e:
            print(f"❌ Error fetching sales: {e}")
            return []

    def get_daily_sales(self):
        """Get today's sales"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT 
                    o.order_id as order_number,
                    o.order_date as sale_date,
                    GROUP_CONCAT(
                        CONCAT(p.name, ' (', oi.quantity, 'x)')
                        SEPARATOR ', '
                    ) as items,
                    o.total_amount as total
                FROM orders o
                JOIN order_items oi ON o.order_id = oi.order_id
                JOIN products p ON oi.product_id = p.product_id
                WHERE DATE(o.order_date) = CURDATE()
                GROUP BY o.order_id
                ORDER BY o.order_date DESC
            """
            cursor.execute(query)
            sales = cursor.fetchall()
            cursor.close()
            return sales
        except Error as e:
            print(f"❌ Error fetching daily sales: {e}")
            return []

    def get_weekly_sales(self):
        """Get this week's sales"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT 
                    o.order_id as order_number,
                    o.order_date as sale_date,
                    GROUP_CONCAT(
                        CONCAT(p.name, ' (', oi.quantity, 'x)')
                        SEPARATOR ', '
                    ) as items,
                    o.total_amount as total
                FROM orders o
                JOIN order_items oi ON o.order_id = oi.order_id
                JOIN products p ON oi.product_id = p.product_id
                WHERE YEARWEEK(o.order_date, 1) = YEARWEEK(CURDATE(), 1)
                GROUP BY o.order_id
                ORDER BY o.order_date DESC
            """
            cursor.execute(query)
            sales = cursor.fetchall()
            cursor.close()
            return sales
        except Error as e:
            print(f"❌ Error fetching weekly sales: {e}")
            return []

    def get_monthly_sales(self):
        """Get this month's sales"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
                SELECT 
                    o.order_id as order_number,
                    o.order_date as sale_date,
                    GROUP_CONCAT(
                        CONCAT(p.name, ' (', oi.quantity, 'x)')
                        SEPARATOR ', '
                    ) as items,
                    o.total_amount as total
                FROM orders o
                JOIN order_items oi ON o.order_id = oi.order_id
                JOIN products p ON oi.product_id = p.product_id
                WHERE MONTH(o.order_date) = MONTH(CURDATE())
                  AND YEAR(o.order_date) = YEAR(CURDATE())
                GROUP BY o.order_id
                ORDER BY o.order_date DESC
            """
            cursor.execute(query)
            sales = cursor.fetchall()
            cursor.close()
            return sales
        except Error as e:
            print(f"❌ Error fetching monthly sales: {e}")
            return []

    def add_product(self, name, category, price, image_filename, stock_quantity=0):
        """Add new product to database with improved error handling"""
        try:
            cursor = self.connection.cursor()

            # Check if product already exists
            cursor.execute("SELECT product_id FROM products WHERE name = %s", (name,))
            existing = cursor.fetchone()

            if existing:
                cursor.close()
                print(f"⚠️ Product '{name}' already exists in database (ID: {existing[0]})")
                return None

            # Insert new product with all required fields
            query = """
                INSERT INTO products 
                (name, category, price, image_filename, stock_quantity, is_active)
                VALUES (%s, %s, %s, %s, %s, 1)
            """

            cursor.execute(query, (
                name,
                category,
                float(price),
                image_filename,
                int(stock_quantity)
            ))

            self.connection.commit()
            product_id = cursor.lastrowid
            cursor.close()

            print(f"✅ Product '{name}' added to database (ID: {product_id})")
            return product_id

        except mysql.connector.Error as e:
            # Handle specific MySQL errors
            if e.errno == 1054:  # Unknown column
                print(f"❌ Database schema error: {e}")
                print("💡 Check your database table structure")
            elif e.errno == 1062:  # Duplicate entry
                print(f"⚠️ Product '{name}' already exists")
            else:
                print(f"❌ Database error adding product: {e}")

            import traceback
            traceback.print_exc()
            return None

        except Exception as e:
            print(f"❌ Unexpected error adding product: {e}")
            import traceback
            traceback.print_exc()
            return None

    def update_stock(self, product_name, quantity_to_add, cashier=None):
        """Add stock to existing product WITH LOGGING"""
        try:
            cursor = self.connection.cursor(dictionary=True)

            # Get product info
            cursor.execute("SELECT product_id, stock_quantity FROM products WHERE name = %s", (product_name,))
            result = cursor.fetchone()

            if not result:
                cursor.close()
                return False

            product_id = result['product_id']
            current_stock = result['stock_quantity'] if result['stock_quantity'] is not None else 0
            new_stock = current_stock + int(quantity_to_add)

            # Update stock
            query = """
                    UPDATE products 
                    SET stock_quantity = %s 
                    WHERE product_id = %s
                """
            cursor.execute(query, (new_stock, product_id))
            self.connection.commit()
            cursor.close()

            # 🔥 Log the movement
            self.log_stock_movement(
                product_id=product_id,
                movement_type='IN',
                quantity=int(quantity_to_add),
                previous_stock=current_stock,
                new_stock=new_stock,
                reference_type='RESTOCK',
                notes=f"Added {quantity_to_add} units to '{product_name}'",
                cashier=cashier
            )

            print(f"✅ Added {quantity_to_add} units to '{product_name}' (logged)")
            return True

        except Error as e:
            print(f"❌ Error updating stock: {e}")
            return False

    def create_receipt(self, order_id, amount_paid, payment_method="Cash", customer_name="Walk-in Customer"):
        """Create receipt for an order"""
        try:
            cursor = self.connection.cursor(dictionary=True)

            # Get order details
            cursor.execute("""
                SELECT total_amount FROM orders WHERE order_id = %s
            """, (order_id,))
            order = cursor.fetchone()

            if not order:
                raise ValueError(f"Order {order_id} not found")

            total_amount = float(order['total_amount'])
            amount_paid = float(amount_paid)
            change_amount = amount_paid - total_amount

            # Generate receipt number
            receipt_number = f"RCP-{datetime.now().strftime('%Y%m%d')}-{order_id:05d}"

            # Insert receipt
            query = """
                INSERT INTO receipts 
                (order_id, receipt_number, customer_name, payment_method, 
                 amount_paid, change_amount, receipt_date)
                VALUES (%s, %s, %s, %s, %s, %s, NOW())
            """
            cursor.execute(query, (
                order_id,
                receipt_number,
                customer_name,
                payment_method,
                amount_paid,
                change_amount
            ))

            self.connection.commit()
            receipt_id = cursor.lastrowid
            cursor.close()

            print(f"✅ Receipt {receipt_number} created successfully")
            return receipt_id

        except Error as e:
            print(f"❌ Error creating receipt: {e}")
            return None

    def get_receipt_details(self, receipt_id):
        """Get complete receipt details with order items"""
        try:
            cursor = self.connection.cursor(dictionary=True)

            query = """
                SELECT 
                    r.*,
                    o.order_date,
                    o.discount_percent,
                    o.total_amount
                FROM receipts r
                JOIN orders o ON r.order_id = o.order_id
                WHERE r.receipt_id = %s
            """
            cursor.execute(query, (receipt_id,))
            receipt = cursor.fetchone()

            if receipt:
                # Get order items
                cursor.execute("""
                    SELECT 
                        p.name,
                        oi.quantity,
                        oi.unit_price,
                        (oi.quantity * oi.unit_price) as total
                    FROM order_items oi
                    JOIN products p ON oi.product_id = p.product_id
                    WHERE oi.order_id = %s
                """, (receipt['order_id'],))

                receipt['items'] = cursor.fetchall()
                receipt['subtotal'] = sum(float(item['total']) for item in receipt['items'])

            cursor.close()
            return receipt

        except Error as e:
            print(f"❌ Error fetching receipt: {e}")
            return None

    def seed_initial_products(self, products_list):
        """Populate database with initial products if empty"""
        try:
            cursor = self.connection.cursor()

            # Check if products table is empty
            cursor.execute("SELECT COUNT(*) FROM products")
            count = cursor.fetchone()[0]

            if count > 0:
                print(f"ℹ️ Products table already has {count} products, skipping seed")
                cursor.close()
                return False

            print("🌱 Seeding database with initial products...")

            inserted = 0
            for product in products_list:
                try:
                    query = """
                        INSERT INTO products 
                        (name, category, price, image_filename, stock_quantity, is_active)
                        VALUES (%s, %s, %s, %s, 0, 1)
                    """
                    cursor.execute(query, (
                        product["name"],
                        product["category"],
                        float(product["price"]),
                        product["img"]
                    ))
                    inserted += 1
                except mysql.connector.IntegrityError:
                    # Product already exists, skip
                    continue

            self.connection.commit()
            cursor.close()

            print(f"✅ Seeded {inserted} products into database")
            return True

        except Error as e:
            print(f"❌ Error seeding products: {e}")
            return False