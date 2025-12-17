import os

# FILE PATHS
ASSET_ROOT = "images"
LOGO_FILE = "logo.png"
WELCOME_BG = "main.png"

# THEME COLORS
COLORS = {
    "warm_beige": "#C9B59C",
    "light_bg": "#ECE1D3",
    "dark_brown": "#493628",
    "white": "#FFFFFF",
    "black": "#000000",
    "accent_red": "#931106",
    "accent_orange": "#D07B25",
    "accent_green": "#3C873E",
}

# FONT
APP_FONT_FAMILY = "Montserrat"

# PRODUCTS LIST
PRODUCTS = [
    {"name": "Mocha", "price": 130, "img": "Mocha.jpg", "category": "Caffeine"},
    {"name": "Espresso", "price": 140, "img": "Espresso.jpg", "category": "Caffeine"},
    {"name": "Latte", "price": 150, "img": "Latte.jpg", "category": "Caffeine"},
    {"name": "Caramel Latte", "price": 160, "img": "Caramel Latte.jpg", "category": "Caffeine"},
    {"name": "Cold Brew", "price": 170, "img": "Cold Brew.jpg", "category": "Caffeine"},
    {"name": "Irish Coffee", "price": 180, "img": "Irish Coffee.jpg", "category": "Caffeine"},
    {"name": "Affogato", "price": 190, "img": "Affogato.jpg", "category": "Caffeine"},
    {"name": "Brewed Coffee", "price": 85, "img": "Brewed Coffee.jpg", "category": "Caffeine"},
    {"name": "Caramel Macchiato", "price": 140, "img": "Caramel Macchiato.jpg", "category": "Caffeine"},
    {"name": "Es. Con Panna", "price": 145, "img": "Espresso Con Panna.jpg", "category": "Caffeine"},
    {"name": "Flat White", "price": 125, "img": "Flat White.jpg", "category": "Caffeine"},
    {"name": "Hazelnut Coffee", "price": 145, "img": "Hazelnut Coffe.jpg", "category": "Caffeine"},
    {"name": "Hot Americano", "price": 100, "img": "Hot Americano.jpg", "category": "Caffeine"},
    {"name": "Iced Latte", "price": 125, "img": "Ice Latte.jpg", "category": "Caffeine"},
    {"name": "Iced Americano", "price": 110, "img": "Iced Americano.jpg", "category": "Caffeine"},
    {"name": "Macchiato", "price": 140, "img": "Macchiato.jpg", "category": "Caffeine"},
    {"name": "Mocha Frappe", "price": 150, "img": "Mocha Frappe.jpg", "category": "Caffeine"},
    {"name": "Vanilla Latte", "price": 140, "img": "Vanilla Latte.jpg", "category": "Caffeine"},
    {"name": "White Choco Mocha", "price": 160, "img": "White Chocolate Mocha.jpg", "category": "Caffeine"},
    {"name": "Cappuccino", "price": 120, "img": "Cappuccino.jpg", "category": "Caffeine"},
    {"name": "Apple Juice", "price": 115, "img": "Apple Juice.jpg", "category": "Beverages"},
    {"name": "Fresh Orange Juice", "price": 120, "img": "Fresh Orange Juice.jpg", "category": "Beverages"},
    {"name": "Bottled Water", "price": 50, "img": "Bottled Water.jpg", "category": "Beverages"},
    {"name": "Sparkling Water", "price": 70, "img": "Sparkling Water.jpg", "category": "Beverages"},
    {"name": "Iced Chocolate", "price": 125, "img": "Iced Chocolate.jpg", "category": "Beverages"},
    {"name": "Chocolate Milkshake", "price": 135, "img": "Chocolate Milkshake.jpg", "category": "Beverages"},
    {"name": "Avocado Shake", "price": 150, "img": "Avocado Shake.jpg", "category": "Beverages"},
    {"name": "Banana Shake", "price": 130, "img": "Banana Shake.jpg", "category": "Beverages"},
    {"name": "Mango Smoothie", "price": 140, "img": "Mango Smoothie.jpg", "category": "Beverages"},
    {"name": "Strawberry Smoothie", "price": 140, "img": "Strawberry Smoothie.jpg", "category": "Beverages"},
    {"name": "Peppermint Tea", "price": 95, "img": "Peppermint Tea.jpg", "category": "Beverages"},
    {"name": "Black Tea", "price": 85, "img": "Black Tea.jpg", "category": "Beverages"},
    {"name": "Green Tea", "price": 90, "img": "Green Tea.jpg", "category": "Beverages"},
    {"name": "Lemon Iced Tea", "price": 95, "img": "Lemon Iced Tea.jpg", "category": "Beverages"},
    {"name": "Thai Iced Tea", "price": 115, "img": "Thai Iced Tea.jpg", "category": "Beverages"},
    {"name": "Milk Tea", "price": 110, "img": "Milk Tea.jpg", "category": "Beverages"},
    {"name": "Iced Matcha", "price": 130, "img": "Iced Matcha.jpg", "category": "Beverages"},
    {"name": "Chai Tea Latte", "price": 125, "img": "Chai Tea Latte.jpg", "category": "Beverages"},
    {"name": "Matcha Latte", "price": 135, "img": "Matcha Latte.jpg", "category": "Beverages"},
    {"name": "Hot Chocolate", "price": 120, "img": "Hot Chocolate.jpg", "category": "Beverages"},
    {"name": "Blueberry Muffin", "price": 95, "img": "Blueberry Muffin.jpg", "category": "Pastries"},
    {"name": "Chocolate Muffin", "price": 95, "img": "Chocolate Muffin.jpg", "category": "Pastries"},
    {"name": "Croissant", "price": 85, "img": "Croissant.jpg", "category": "Pastries"},
    {"name": "Almond Croissant", "price": 100, "img": "Almond Croissant.jpg", "category": "Pastries"},
    {"name": "Cinnamon Roll", "price": 110, "img": "Cinnamon Roll.jpg", "category": "Pastries"},
    {"name": "Banana Bread", "price": 90, "img": "Banana Bread.jpg", "category": "Pastries"},
    {"name": "Cheesecake Slice", "price": 130, "img": "Cheesecake Slice.jpg", "category": "Pastries"},
    {"name": "Chocolate Cheesecake", "price": 135, "img": "Choco Cheesecake.jpg", "category": "Pastries"},
    {"name": "Carrot Cake", "price": 125, "img": "Carrot Cake.jpg", "category": "Pastries"},
    {"name": "Apple Pie", "price": 120, "img": "Apple Pie.jpg", "category": "Pastries"},
    {"name": "Brownie", "price": 80, "img": "Brownie.jpg", "category": "Pastries"},
    {"name": "Donut", "price": 75, "img": "Donuts.jpg", "category": "Pastries"},
    {"name": "Custard Danish", "price": 100, "img": "Custard Danish.jpg", "category": "Pastries"},
    {"name": "Cream Puff", "price": 95, "img": "Cream Puff.jpg", "category": "Pastries"},
    {"name": "Red Velvet Cupcake", "price": 110, "img": "Redvelvet cupcake.jpg", "category": "Pastries"},
    {"name": "Tiramisu Cup", "price": 140, "img": "Tiramisu.jpg", "category": "Pastries"},
    {"name": "Butter Cookie", "price": 65, "img": "Butter Cookie.jpg", "category": "Pastries"},
    {"name": "Chocolate Chip Cookie", "price": 75, "img": "Chocolate Chip Cookie.jpg", "category": "Pastries"},
    {"name": "Macaron", "price": 90, "img": "Macaron.jpg", "category": "Pastries"},
    {"name": "Scone", "price": 85, "img": "Scone.jpg", "category": "Pastries"},
]