# ☕🍰 Maison Kofi Coffee Shop Management System

*"Life begins after coffee."*

A comprehensive Python-based Point-of-Sale (POS) and inventory management system designed specifically for coffee shops and cafés. Built with PySide6 and MySQL, this system streamlines daily operations from order taking to inventory tracking and sales reporting.

---

## 📋 Table of Contents

- [Features](#-features)
- [System Requirements](#-system-requirements)
- [Installation](#-installation)
- [Database Setup](#️-database-setup)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Security Features](#-security-features)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)
- [Authors](#-authors)

---

## ✨ Features

### 🛒 Order Management
- **Categorized Menu Display:** Products organized into Caffeine, Beverages, and Pastries
- **Real-time Cart Management:** Add, remove, and modify items with live subtotal calculations
- **Discount System:** Apply percentage-based discounts to orders
- **Payment Processing:** Cash payment handling with automatic change calculation
- **Digital Receipts:** Generate and print detailed transaction receipts

### 📦 Inventory Management
- **Real-time Stock Tracking:** Automatic inventory updates with each sale
- **Product Management:** Add new products with images, prices, and categories
- **Stock Replenishment:** Easy-to-use interface for restocking items
- **Low Stock Alerts:** Automatic notifications when inventory runs low
- **Comprehensive Audit Trail:** Track all stock movements with timestamps and user attribution

### 📊 Sales Analytics
- **Multiple Report Views:** Daily, Weekly, Monthly, and All-Time sales reports
- **Search & Filter:** Find transactions by Order ID, items, or date
- **CSV Export:** Export sales data for external analysis
- **Auto-refresh Dashboard:** Real-time data updates every 3 seconds
- **Transaction History:** Complete record of all sales with itemized details

### 🔐 Security & Authentication
- **User Authentication:** Secure login system for cashiers
- **Password Strength Validation:** Enforced strong password requirements
  - Minimum 8 characters
  - Uppercase and lowercase letters
  - Numbers and special characters
- **Password Recovery:** Built-in password recovery system
- **Session Management:** Optional "Stay Logged In" feature

### 🎨 User Interface
- **Modern Design:** Coffee-themed brown and beige color scheme
- **Intuitive Navigation:** Icon-based sidebar for easy access to all features
- **Responsive Layout:** Adaptive design for different screen sizes
- **Visual Product Cards:** Product images with rounded corners and hover effects
- **Confirmation Dialogs:** User-friendly prompts for critical actions

---

## 💻 System Requirements

### Software Requirements
- **Python:** 3.8 or higher
- **MySQL Server:** 5.7 or higher (via XAMPP recommended)
- **Operating System:** Windows 10/11, macOS, or Linux

### Python Dependencies
```
PySide6>=6.4.0
mysql-connector-python>=8.0.0
```

### Hardware Requirements
- **Processor:** Dual-core 2.0 GHz or better
- **RAM:** 4GB minimum (8GB recommended)
- **Storage:** 500MB free space
- **Display:** 1366x768 minimum resolution

---

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/maison-kofi.git
cd maison-kofi
```

### 2. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install XAMPP (if not installed)
- Download from [https://www.apachefriends.org](https://www.apachefriends.org)
- Install and start MySQL service

---

## 🗄️ Database Setup

### 1. Start XAMPP
- Open XAMPP Control Panel
- Start **Apache** and **MySQL** services

### 2. Create Database
Access phpMyAdmin at `http://localhost/phpmyadmin` and run:
```sql
CREATE DATABASE CoffeeShopSystem_DB;
USE CoffeeShopSystem_DB;
```

### 3. Import Database Schema
```sql
-- Cashiers Table
CREATE TABLE cashiers (
    cashier_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Products Table
CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category ENUM('Caffeine', 'Beverages', 'Pastries') NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    image_filename VARCHAR(255),
    stock_quantity INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Orders Table
CREATE TABLE orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    discount_percent DECIMAL(5,2) DEFAULT 0,
    total_amount DECIMAL(10,2) NOT NULL
);

-- Order Items Table
CREATE TABLE order_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    product_id INT,
    quantity INT NOT NULL,
    unit_price DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- Receipts Table
CREATE TABLE receipts (
    receipt_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    receipt_number VARCHAR(50) UNIQUE NOT NULL,
    customer_name VARCHAR(100) DEFAULT 'Walk-in Customer',
    payment_method VARCHAR(20) DEFAULT 'Cash',
    amount_paid DECIMAL(10,2) NOT NULL,
    change_amount DECIMAL(10,2) NOT NULL,
    cashier VARCHAR(50),
    receipt_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
);

-- Stock Movements Table
CREATE TABLE stock_movements (
    movement_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT,
    movement_type ENUM('IN', 'OUT') NOT NULL,
    quantity INT NOT NULL,
    previous_stock INT,
    new_stock INT,
    reference_type VARCHAR(50),
    reference_id INT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
```

### 4. Configure Database Connection
Edit the database credentials in `mk_main.py`:
```python
self.db = Database(
    host="localhost",
    user="root",
    password="",  # Your MySQL password
    database="CoffeeShopSystem_DB"
)
```

### 5. Add Product Images
- Place all product images in the `images/` directory
- Supported formats: JPG, PNG, JPEG, BMP

---

## 🎯 Usage

### Starting the Application
```bash
python mk_main.py
```

### Default Login
The system will prompt you to register a new cashier account on first run.

**Password Requirements:**
- Minimum 8 characters
- At least one uppercase letter (A-Z)
- At least one lowercase letter (a-z)
- At least one number (0-9)
- At least one special character (!@#$%^&*)

### Main Workflow

#### 1. Login
- Enter username and password
- Click "Login" or press Enter

#### 2. Taking Orders
- Select category (Caffeine/Beverages/Pastries)
- Click product cards to add to cart
- Adjust discount percentage if needed
- Click "Pay" to checkout

#### 3. Checkout Process
- Review order summary
- Enter payment amount
- System calculates change automatically
- Confirm payment to complete transaction

#### 4. Receipt Generation
- Receipt displays automatically after successful payment
- Print or save receipt as TXT file
- Receipt includes: Order ID, Items, Subtotal, Discount, Total, Payment, Change

#### 5. Managing Inventory
- Navigate to "Stocks" window
- Add new products with images
- Click "(Add Stock)" on product cards to replenish
- System tracks all stock movements

#### 6. Viewing Sales Reports
- Navigate to "Sales" window
- Filter by: All Sales, Daily, Weekly, or Monthly
- Search transactions by Order ID or items
- Export reports as CSV for external analysis

---

## 📁 Project Structure
```
maison-kofi/
│
├── images/                      # Product images and icons
│   ├── logo.png
│   ├── main.png
│   ├── home.png
│   ├── menu.png
│   ├── sales.png
│   ├── stocks.png
│   ├── view.png
│   ├── hide.png
│   └── [product images].jpg
│
├── mk_main.py                  # Application entry point
├── CoffeeSys_Database.py       # Database operations and queries
├── auth_windows.py             # Login, Register, Password Recovery
├── order_window.py             # Order management interface
├── sales_window.py             # Sales reports and analytics
├── stocks_window.py            # Inventory management
├── welcome_screen.py           # Landing page
├── dialogs.py                  # Confirmation and input dialogs
├── widgets.py                  # Custom UI components
├── utils.py                    # Helper functions
├── constants.py                # App constants and configuration
│
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── .gitignore                  # Git ignore rules
```

### Key Files Description

| File | Purpose |
|------|---------|
| `mk_main.py` | Main application window and navigation controller |
| `CoffeeSys_Database.py` | All database operations (CRUD, queries, transactions) |
| `auth_windows.py` | User authentication with password validation |
| `order_window.py` | Product display, cart management, and checkout |
| `sales_window.py` | Sales reports with filtering and CSV export |
| `stocks_window.py` | Inventory management and product additions |
| `dialogs.py` | Reusable dialog components (payment, receipts, stock) |
| `widgets.py` | Custom widgets (IconButton, PasswordField, CoffeeCard) |
| `utils.py` | Utility functions (image processing, message boxes) |
| `constants.py` | Color scheme, file paths, and product catalog |

---

## 🔒 Security Features

### Password Validation
The system enforces strong password requirements during registration and login:

- ✅ Minimum 8 characters
- ✅ At least one lowercase letter (a-z)
- ✅ At least one uppercase letter (A-Z)
- ✅ At least one number (0-9)
- ✅ At least one special character (!@#$%^&*)
- ✅ Combination of letters and numbers

**Visual Feedback:**
- Real-time validation error display
- Compact error labels with specific missing requirements
- Message box with detailed password requirements

### Password Recovery
- Username-based password recovery
- Displays existing password (not recommended for production)
- **Note:** For production, implement email-based password reset

### Audit Trail
- All stock movements logged with:
  - Cashier name
  - Timestamp
  - Movement type (IN/OUT)
  - Quantity changed
  - Previous and new stock levels
  - Reference type and ID

---

## 📸 Screenshots

### Welcome Screen
<img width="959" height="539" alt="WelcomePage" src="https://github.com/user-attachments/assets/79329d25-f7b0-4fad-82da-86e9a128441d" />


### Login Window
<img width="959" height="539" alt="LoginPage(new)" src="https://github.com/user-attachments/assets/bbe33142-8337-4916-b773-1502db20a3cc" />


### Order Window
<img width="959" height="539" alt="OrderWindow(Caffeine)" src="https://github.com/user-attachments/assets/8f04f4e2-650b-4684-b3c8-12afe29c1c6f" />


### Payment Confirmation
<img width="959" height="539" alt="ConfirmCheckoutDialog" src="https://github.com/user-attachments/assets/bf25af76-a8e8-4208-9257-3603cd047cb8" />


### Receipt
<img width="1919" height="1079" alt="ReceiptWindow2 (2)" src="https://github.com/user-attachments/assets/ef2ed6d8-19b4-4895-ae82-684183898849" />


### Sales Report
<img width="959" height="539" alt="SalesWindow" src="https://github.com/user-attachments/assets/402f00cf-7e32-4f17-8967-da84b8ae0e7b" />


### Stock Management
<img width="959" height="539" alt="StocksWindow" src="https://github.com/user-attachments/assets/a00365b5-4cea-46b4-9e39-58e214a980c4" />


---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

### Reporting Issues
- Use the GitHub Issues tab
- Provide detailed description
- Include error messages and screenshots
- Specify Python and MySQL versions

### Pull Requests
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Style
- Follow PEP 8 guidelines
- Add docstrings to functions
- Comment complex logic
- Use meaningful variable names

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Authors

**Lyka Jane L. Cabillan**
- Role: UX/UI Design
- GitHub: [@lykacabillan](https://github.com/lykacabillan)

**Jasmine Z. Cadeliña**
- Role: Back-End Development
- GitHub: [@jasminecadelina](https://github.com/jasminecadelina)

### Course Information
- **Course:** CS26/L - Software Fundamentals Developments (4381)
- **Semester:** December 2025

---

## 🙏 Acknowledgments

- **PySide6** for the excellent Python Qt bindings
- **MySQL** for robust database management
- **XAMPP** for simplified MySQL deployment
- All open-source contributors whose libraries made this project possible
- Coffee lovers worldwide who inspired this system ☕

---


<div align="center">

**Made with ☕ and ❤️ by the Maison Kofi Team**

⭐ Star this repository if you find it helpful!

</div>
