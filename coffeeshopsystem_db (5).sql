-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 16, 2025 at 05:22 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `coffeeshopsystem_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `cashiers`
--

CREATE TABLE `cashiers` (
  `cashier_id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `cashiers`
--

INSERT INTO `cashiers` (`cashier_id`, `username`, `password`) VALUES
(1, 'admin', 'password123'),
(2, 'jasmine1', '12345'),
(3, 'Ljc', 'test1'),
(4, 'mk', '1205');

-- --------------------------------------------------------

--
-- Stand-in structure for view `low_stock_products`
-- (See below for the actual view)
--
CREATE TABLE `low_stock_products` (
`product_id` int(11)
,`name` varchar(100)
,`category` varchar(50)
,`stock_quantity` int(11)
,`min_stock_level` int(11)
,`needed_quantity` bigint(12)
);

-- --------------------------------------------------------

--
-- Table structure for table `orders`
--

CREATE TABLE `orders` (
  `order_id` int(11) NOT NULL,
  `order_date` datetime NOT NULL,
  `discount_percent` decimal(5,2) DEFAULT 0.00,
  `total_amount` decimal(10,2) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `orders`
--

INSERT INTO `orders` (`order_id`, `order_date`, `discount_percent`, `total_amount`, `created_at`) VALUES
(1, '2025-11-30 21:52:41', 3.00, 470.45, '2025-11-30 14:52:41'),
(2, '2025-11-30 21:53:05', 3.00, 242.50, '2025-11-30 14:53:05'),
(3, '2025-12-01 22:39:52', 3.00, 349.20, '2025-12-01 15:39:52'),
(4, '2025-12-01 23:03:16', 3.00, 184.30, '2025-12-01 16:03:16'),
(5, '2025-12-05 09:36:38', 0.00, 290.00, '2025-12-05 02:36:38'),
(6, '2025-12-05 09:45:30', 10.00, 126.00, '2025-12-05 02:45:30'),
(7, '2025-12-05 09:48:43', 10.00, 171.00, '2025-12-05 02:48:43'),
(8, '2025-12-05 09:52:40', 10.00, 1683.00, '2025-12-05 02:52:40'),
(9, '2025-12-05 10:15:17', 3.00, 145.50, '2025-12-05 03:15:17'),
(10, '2025-12-05 10:37:54', 3.00, 145.50, '2025-12-05 03:37:54'),
(11, '2025-12-07 15:15:27', 3.00, 339.50, '2025-12-07 08:15:27'),
(12, '2025-12-07 15:29:15', 3.00, 470.45, '2025-12-07 08:29:15'),
(13, '2025-12-07 15:31:12', 3.00, 276.45, '2025-12-07 08:31:12'),
(14, '2025-12-07 15:35:37', 3.00, 237.65, '2025-12-07 08:35:37'),
(15, '2025-12-07 15:44:31', 3.00, 135.80, '2025-12-07 08:44:31'),
(16, '2025-12-07 15:48:40', 3.00, 145.50, '2025-12-07 08:48:40'),
(17, '2025-12-07 16:00:32', 0.00, 150.00, '2025-12-07 09:00:32'),
(18, '2025-12-07 16:02:18', 3.00, 145.50, '2025-12-07 09:02:18'),
(19, '2025-12-07 16:06:51', 0.00, 120.00, '2025-12-07 09:06:51'),
(20, '2025-12-07 16:11:13', 3.00, 145.50, '2025-12-07 09:11:13'),
(21, '2025-12-07 16:16:44', 0.00, 140.00, '2025-12-07 09:16:44'),
(22, '2025-12-07 16:18:34', 3.00, 320.10, '2025-12-07 09:18:34'),
(23, '2025-12-07 22:01:37', 3.00, 358.90, '2025-12-07 15:01:37'),
(24, '2025-12-09 07:48:54', 3.00, 455.90, '2025-12-09 00:48:54'),
(25, '2025-12-09 08:11:32', 3.00, 174.60, '2025-12-09 01:11:32'),
(26, '2025-12-09 08:12:21', 3.00, 271.60, '2025-12-09 01:12:21'),
(27, '2025-12-09 08:21:57', 3.00, 261.90, '2025-12-09 01:21:57'),
(28, '2025-12-09 08:22:32', 3.00, 87.30, '2025-12-09 01:22:32'),
(29, '2025-12-09 08:30:34', 3.00, 184.30, '2025-12-09 01:30:34'),
(30, '2025-12-09 08:49:50', 3.00, 155.20, '2025-12-09 01:49:50'),
(31, '2025-12-09 21:10:46', 0.00, 145.00, '2025-12-09 14:10:46'),
(32, '2025-12-09 21:12:49', 0.00, 950.00, '2025-12-09 14:12:49'),
(33, '2025-12-10 08:56:37', 5.00, 266.00, '2025-12-10 01:56:37'),
(34, '2025-12-10 09:10:54', 3.00, 145.50, '2025-12-10 02:10:54'),
(35, '2025-12-10 13:13:36', 3.00, 407.40, '2025-12-10 06:13:36'),
(36, '2025-12-10 13:24:01', 3.00, 145.50, '2025-12-10 06:24:01'),
(37, '2025-12-10 13:27:36', 3.00, 145.50, '2025-12-10 06:27:36'),
(38, '2025-12-10 13:29:21', 3.00, 145.50, '2025-12-10 06:29:21'),
(39, '2025-12-10 13:34:35', 3.00, 135.80, '2025-12-10 06:34:35'),
(40, '2025-12-10 13:35:25', 3.00, 135.80, '2025-12-10 06:35:25'),
(41, '2025-12-14 21:44:58', 3.00, 145.50, '2025-12-14 14:44:58'),
(42, '2025-12-14 21:50:06', 3.00, 184.30, '2025-12-14 14:50:06'),
(43, '2025-12-14 21:51:54', 3.00, 145.50, '2025-12-14 14:51:54'),
(44, '2025-12-14 21:56:00', 3.00, 126.10, '2025-12-14 14:56:00'),
(45, '2025-12-14 22:23:38', 3.00, 174.60, '2025-12-14 15:23:38'),
(46, '2025-12-14 23:26:57', 3.00, 82.45, '2025-12-14 16:26:57'),
(47, '2025-12-16 00:11:44', 3.00, 82.45, '2025-12-15 17:11:44'),
(48, '2025-12-16 08:23:00', 3.00, 126.10, '2025-12-16 01:23:00'),
(49, '2025-12-16 09:07:51', 3.00, 97.00, '2025-12-16 02:07:51'),
(50, '2025-12-16 09:09:30', 0.00, 145.00, '2025-12-16 02:09:30'),
(51, '2025-12-16 09:15:43', 0.00, 90.00, '2025-12-16 02:15:43'),
(52, '2025-12-16 09:17:21', 3.00, 135.80, '2025-12-16 02:17:21'),
(53, '2025-12-16 09:18:43', 3.00, 135.80, '2025-12-16 02:18:43'),
(54, '2025-12-16 09:20:50', 3.00, 116.40, '2025-12-16 02:20:50'),
(55, '2025-12-16 09:23:42', 0.00, 75.00, '2025-12-16 02:23:42'),
(56, '2025-12-16 09:25:13', 3.00, 121.25, '2025-12-16 02:25:13'),
(57, '2025-12-16 09:26:02', 3.00, 126.10, '2025-12-16 02:26:02'),
(58, '2025-12-16 09:26:56', 3.00, 130.95, '2025-12-16 02:26:56'),
(59, '2025-12-16 09:27:55', 0.00, 110.00, '2025-12-16 02:27:55'),
(60, '2025-12-16 09:29:57', 0.00, 90.00, '2025-12-16 02:29:57'),
(61, '2025-12-16 09:32:02', 3.00, 87.30, '2025-12-16 02:32:02'),
(62, '2025-12-16 09:33:30', 0.00, 120.00, '2025-12-16 02:33:30'),
(63, '2025-12-16 09:34:44', 0.00, 125.00, '2025-12-16 02:34:44'),
(64, '2025-12-16 09:35:38', 3.00, 135.80, '2025-12-16 02:35:38'),
(65, '2025-12-16 09:36:44', 0.00, 115.00, '2025-12-16 02:36:44'),
(66, '2025-12-16 09:38:03', 1.00, 99.00, '2025-12-16 02:38:03'),
(67, '2025-12-16 09:40:03', 3.00, 97.00, '2025-12-16 02:40:03'),
(68, '2025-12-16 09:43:32', 3.00, 121.25, '2025-12-16 02:43:32'),
(69, '2025-12-16 09:45:57', 3.00, 135.80, '2025-12-16 02:45:57'),
(70, '2025-12-16 09:47:40', 0.00, 115.00, '2025-12-16 02:47:40'),
(71, '2025-12-16 09:51:57', 3.00, 121.25, '2025-12-16 02:51:57'),
(72, '2025-12-16 09:53:29', 1.00, 178.20, '2025-12-16 02:53:29'),
(73, '2025-12-16 09:57:35', 3.00, 63.05, '2025-12-16 02:57:35'),
(74, '2025-12-16 09:59:47', 3.00, 106.70, '2025-12-16 02:59:47'),
(75, '2025-12-16 10:01:02', 3.00, 130.95, '2025-12-16 03:01:02'),
(76, '2025-12-16 19:45:23', 3.00, 63.05, '2025-12-16 12:45:23'),
(77, '2025-12-16 22:15:02', 3.00, 184.30, '2025-12-16 15:15:02'),
(78, '2025-12-16 22:18:13', 3.00, 126.10, '2025-12-16 15:18:13'),
(79, '2025-12-16 22:18:37', 3.00, 155.20, '2025-12-16 15:18:37'),
(80, '2025-12-16 22:59:30', 3.00, 82.45, '2025-12-16 15:59:30'),
(81, '2025-12-16 23:02:04', 3.00, 116.40, '2025-12-16 16:02:04'),
(82, '2025-12-16 23:05:11', 3.00, 135.80, '2025-12-16 16:05:11'),
(83, '2025-12-16 23:10:05', 3.00, 116.40, '2025-12-16 16:10:05'),
(84, '2025-12-16 23:11:53', 3.00, 135.80, '2025-12-16 16:11:53'),
(85, '2025-12-16 23:14:27', 3.00, 164.90, '2025-12-16 16:14:27'),
(86, '2025-12-16 23:16:41', 3.00, 116.40, '2025-12-16 16:16:41');

-- --------------------------------------------------------

--
-- Table structure for table `order_items`
--

CREATE TABLE `order_items` (
  `item_id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL,
  `product_id` int(11) NOT NULL,
  `quantity` int(11) NOT NULL,
  `unit_price` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `order_items`
--

INSERT INTO `order_items` (`item_id`, `order_id`, `product_id`, `quantity`, `unit_price`) VALUES
(1, 1, 20, 2, 120.00),
(2, 1, 27, 1, 150.00),
(3, 1, 41, 1, 95.00),
(4, 2, 55, 1, 110.00),
(5, 2, 56, 1, 140.00),
(6, 3, 20, 1, 120.00),
(7, 3, 27, 1, 150.00),
(8, 3, 46, 1, 90.00),
(9, 4, 7, 1, 190.00),
(10, 16, 3, 1, 150.00),
(11, 17, 3, 1, 150.00),
(12, 18, 3, 1, 150.00),
(13, 19, 22, 1, 120.00),
(14, 20, 3, 1, 150.00),
(15, 21, 9, 1, 140.00),
(16, 22, 14, 1, 125.00),
(17, 22, 37, 1, 130.00),
(18, 22, 58, 1, 75.00),
(19, 23, 18, 1, 140.00),
(20, 23, 26, 1, 135.00),
(21, 23, 41, 1, 95.00),
(22, 24, 3, 1, 150.00),
(23, 24, 16, 1, 140.00),
(24, 24, 24, 1, 70.00),
(25, 24, 45, 1, 110.00),
(26, 25, 6, 1, 180.00),
(27, 26, 18, 2, 140.00),
(28, 27, 5, 1, 170.00),
(29, 27, 44, 1, 100.00),
(30, 28, 46, 1, 90.00),
(31, 29, 7, 1, 190.00),
(32, 30, 4, 1, 160.00),
(33, 31, 10, 1, 145.00),
(34, 32, 7, 5, 190.00),
(35, 33, 9, 1, 140.00),
(36, 33, 46, 1, 90.00),
(37, 33, 23, 1, 50.00),
(38, 34, 3, 1, 150.00),
(39, 35, 4, 1, 160.00),
(40, 35, 27, 1, 150.00),
(41, 35, 55, 1, 110.00),
(42, 36, 3, 1, 150.00),
(43, 37, 3, 1, 150.00),
(44, 38, 3, 1, 150.00),
(45, 39, 2, 1, 140.00),
(46, 40, 2, 1, 140.00),
(47, 41, 3, 1, 150.00),
(48, 42, 7, 1, 190.00),
(49, 43, 3, 1, 150.00),
(50, 44, 1, 1, 130.00),
(51, 45, 6, 1, 180.00),
(52, 46, 8, 1, 85.00),
(53, 47, 8, 1, 85.00),
(54, 48, 28, 1, 130.00),
(55, 49, 13, 1, 100.00),
(56, 50, 10, 1, 145.00),
(57, 51, 33, 1, 90.00),
(58, 52, 16, 1, 140.00),
(59, 53, 9, 1, 140.00),
(60, 54, 40, 1, 120.00),
(61, 55, 58, 1, 75.00),
(62, 56, 49, 1, 125.00),
(63, 57, 47, 1, 130.00),
(64, 58, 48, 1, 135.00),
(65, 59, 45, 1, 110.00),
(66, 60, 59, 1, 90.00),
(67, 61, 46, 1, 90.00),
(68, 62, 50, 1, 120.00),
(69, 63, 14, 1, 125.00),
(70, 64, 16, 1, 140.00),
(71, 65, 35, 1, 115.00),
(72, 66, 13, 1, 100.00),
(73, 67, 13, 1, 100.00),
(74, 68, 11, 1, 125.00),
(75, 69, 2, 1, 140.00),
(76, 70, 21, 1, 115.00),
(77, 71, 25, 1, 125.00),
(78, 72, 6, 1, 180.00),
(79, 73, 57, 1, 65.00),
(80, 74, 15, 1, 110.00),
(81, 75, 39, 1, 135.00),
(82, 76, 63, 1, 65.00),
(83, 77, 7, 1, 190.00),
(84, 78, 1, 1, 130.00),
(85, 79, 19, 1, 160.00),
(86, 80, 8, 1, 85.00),
(87, 81, 20, 1, 120.00),
(88, 82, 9, 1, 140.00),
(89, 83, 20, 1, 120.00),
(90, 84, 9, 1, 140.00),
(91, 85, 5, 1, 170.00),
(92, 86, 20, 1, 120.00);

-- --------------------------------------------------------

--
-- Table structure for table `products`
--

CREATE TABLE `products` (
  `product_id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `category` varchar(50) NOT NULL,
  `price` decimal(10,2) NOT NULL,
  `image_filename` varchar(255) DEFAULT NULL,
  `stock_quantity` int(11) DEFAULT 0,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `min_stock_level` int(11) DEFAULT 10,
  `is_active` tinyint(1) DEFAULT 1,
  `stock` int(11) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `products`
--

INSERT INTO `products` (`product_id`, `name`, `category`, `price`, `image_filename`, `stock_quantity`, `created_at`, `min_stock_level`, `is_active`, `stock`) VALUES
(1, 'Mocha', 'Caffeine', 130.00, 'Mocha.jpg', 48, '2025-11-30 14:48:05', 10, 1, 0),
(2, 'Espresso', 'Caffeine', 140.00, 'Espresso.jpg', 47, '2025-11-30 14:48:05', 10, 1, 0),
(3, 'Latte', 'Caffeine', 150.00, 'Latte.jpg', 47, '2025-11-30 14:48:05', 10, 1, 2),
(4, 'Caramel Latte', 'Caffeine', 160.00, 'Caramel Latte.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(5, 'Cold Brew', 'Caffeine', 170.00, 'Cold Brew.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(6, 'Irish Coffee', 'Caffeine', 180.00, 'Irish Coffee.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(7, 'Affogato', 'Caffeine', 190.00, 'Affogato.jpg', 47, '2025-11-30 14:48:05', 10, 1, 2),
(8, 'Brewed Coffee', 'Caffeine', 85.00, 'Brewed Coffee.jpg', 48, '2025-11-30 14:48:05', 10, 1, 0),
(9, 'Caramel Macchiato', 'Caffeine', 140.00, 'Caramel Macchiato.jpg', 46, '2025-11-30 14:48:05', 10, 1, 2),
(10, 'Es. Con Panna', 'Caffeine', 145.00, 'Espresso Con Panna.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(11, 'Flat White', 'Caffeine', 125.00, 'Flat White.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(12, 'Hazelnut Coffee', 'Caffeine', 145.00, 'Hazelnut Coffe.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(13, 'Hot Americano', 'Caffeine', 100.00, 'Hot Americano.jpg', 47, '2025-11-30 14:48:05', 10, 1, 0),
(14, 'Iced Latte', 'Caffeine', 125.00, 'Ice Latte.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(15, 'Iced Americano', 'Caffeine', 110.00, 'Iced Americano.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(16, 'Macchiato', 'Caffeine', 140.00, 'Macchiato.jpg', 48, '2025-11-30 14:48:05', 10, 1, 0),
(17, 'Mocha Frappe', 'Caffeine', 150.00, 'Mocha Frappe.jpg', 53, '2025-11-30 14:48:05', 10, 1, 0),
(18, 'Vanilla Latte', 'Caffeine', 140.00, 'Vanilla Latte.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(19, 'White Choco Mocha', 'Caffeine', 160.00, 'White Chocolate Mocha.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(20, 'Cappuccino', 'Caffeine', 120.00, 'Cappuccino.jpg', 44, '2025-11-30 14:48:05', 10, 1, 0),
(21, 'Apple Juice', 'Beverages', 115.00, 'Apple Juice.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(22, 'Fresh Orange Juice', 'Beverages', 120.00, 'Fresh Orange Juice.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(23, 'Bottled Water', 'Beverages', 50.00, 'Bottled Water.jpg', 99, '2025-11-30 14:48:05', 10, 1, 0),
(24, 'Sparkling Water', 'Beverages', 70.00, 'Sparkling Water.jpg', 100, '2025-11-30 14:48:05', 10, 1, 0),
(25, 'Iced Chocolate', 'Beverages', 125.00, 'Iced Chocolate.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(26, 'Chocolate Milkshake', 'Beverages', 135.00, 'Chocolate Milkshake.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(27, 'Avocado Shake', 'Beverages', 150.00, 'Avocado Shake.jpg', 47, '2025-11-30 14:48:05', 10, 1, 0),
(28, 'Banana Shake', 'Beverages', 130.00, 'Banana Shake.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(29, 'Mango Smoothie', 'Beverages', 140.00, 'Mango Smoothie.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(30, 'Strawberry Smoothie', 'Beverages', 140.00, 'Strawberry Smoothie.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(31, 'Peppermint Tea', 'Beverages', 95.00, 'Peppermint Tea.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(32, 'Black Tea', 'Beverages', 85.00, 'Black Tea.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(33, 'Green Tea', 'Beverages', 90.00, 'Green Tea.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(34, 'Lemon Iced Tea', 'Beverages', 95.00, 'Lemon Iced Tea.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(35, 'Thai Iced Tea', 'Beverages', 115.00, 'Thai Iced Tea.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(36, 'Milk Tea', 'Beverages', 110.00, 'Milk Tea.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(37, 'Iced Matcha', 'Beverages', 130.00, 'Iced Matcha.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(38, 'Chai Tea Latte', 'Beverages', 125.00, 'Chai Tea Latte.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(39, 'Matcha Latte', 'Beverages', 135.00, 'Matcha Latte.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(40, 'Hot Chocolate', 'Beverages', 120.00, 'Hot Chocolate.jpg', 49, '2025-11-30 14:48:05', 10, 1, 0),
(41, 'Blueberry Muffin', 'Pastries', 95.00, 'Blueberry Muffin.jpg', 29, '2025-11-30 14:48:05', 10, 1, 0),
(42, 'Chocolate Muffin', 'Pastries', 95.00, 'Chocolate Muffin.jpg', 30, '2025-11-30 14:48:05', 10, 1, 0),
(43, 'Croissant', 'Pastries', 85.00, 'Croissant.jpg', 40, '2025-11-30 14:48:05', 10, 1, 0),
(44, 'Almond Croissant', 'Pastries', 100.00, 'Almond Croissant.jpg', 40, '2025-11-30 14:48:05', 10, 1, 0),
(45, 'Cinnamon Roll', 'Pastries', 110.00, 'Cinnamon Roll.jpg', 29, '2025-11-30 14:48:05', 10, 1, 0),
(46, 'Banana Bread', 'Pastries', 90.00, 'Banana Bread.jpg', 27, '2025-11-30 14:48:05', 10, 1, 0),
(47, 'Cheesecake Slice', 'Pastries', 130.00, 'Cheesecake Slice.jpg', 19, '2025-11-30 14:48:05', 10, 1, 0),
(48, 'Chocolate Cheesecake', 'Pastries', 135.00, 'Choco Cheesecake.jpg', 19, '2025-11-30 14:48:05', 10, 1, 0),
(49, 'Carrot Cake', 'Pastries', 125.00, 'Carrot Cake.jpg', 19, '2025-11-30 14:48:05', 10, 1, 0),
(50, 'Apple Pie', 'Pastries', 120.00, 'Apple Pie.jpg', 19, '2025-11-30 14:48:05', 10, 1, 0),
(51, 'Brownie', 'Pastries', 80.00, 'Brownie.jpg', 40, '2025-11-30 14:48:05', 10, 1, 0),
(52, 'Donut', 'Pastries', 75.00, 'Donuts.jpg', 50, '2025-11-30 14:48:05', 10, 1, 0),
(53, 'Custard Danish', 'Pastries', 100.00, 'Custard Danish.jpg', 30, '2025-11-30 14:48:05', 10, 1, 0),
(54, 'Cream Puff', 'Pastries', 95.00, 'Cream Puff.jpg', 30, '2025-11-30 14:48:05', 10, 1, 0),
(55, 'Red Velvet Cupcake', 'Pastries', 110.00, 'Redvelvet cupcake.jpg', 23, '2025-11-30 14:48:05', 10, 1, 0),
(56, 'Tiramisu Cup', 'Pastries', 140.00, 'Tiramisu.jpg', 19, '2025-11-30 14:48:05', 10, 1, 0),
(57, 'Butter Cookie', 'Pastries', 65.00, 'Butter Cookie.jpg', 59, '2025-11-30 14:48:05', 10, 1, 0),
(58, 'Chocolate Chip Cookie', 'Pastries', 75.00, 'Chocolate Chip Cookie.jpg', 59, '2025-11-30 14:48:05', 10, 1, 0),
(59, 'Macaron', 'Pastries', 90.00, 'Macaron.jpg', 39, '2025-11-30 14:48:05', 10, 1, 0),
(60, 'Scone', 'Pastries', 85.00, 'Scone.jpg', 30, '2025-11-30 14:48:05', 10, 1, 0),
(61, 'Chocolate Almond Croissant', 'Pastries', 100.00, 'Chocolate Almond Croissant.jpg', 10, '2025-12-15 16:49:28', 10, 1, 0),
(62, 'Coke', 'Beverages', 40.00, 'Coke.jpg', 10, '2025-12-15 16:54:49', 10, 1, 0),
(63, 'Blue Lemonade', 'Beverages', 65.00, 'Blue Lemonade.jpg', 9, '2025-12-16 01:46:01', 10, 1, 0),
(65, 'Sprite', 'Beverages', 40.00, 'Sprite.jpg', 0, '2025-12-16 16:21:40', 10, 1, 0);

-- --------------------------------------------------------

--
-- Stand-in structure for view `product_sales_stats`
-- (See below for the actual view)
--
CREATE TABLE `product_sales_stats` (
`product_id` int(11)
,`name` varchar(100)
,`category` varchar(50)
,`total_orders` bigint(21)
,`total_quantity_sold` decimal(32,0)
,`total_revenue` decimal(42,2)
);

-- --------------------------------------------------------

--
-- Table structure for table `receipts`
--

CREATE TABLE `receipts` (
  `receipt_id` int(11) NOT NULL,
  `order_id` int(11) NOT NULL,
  `receipt_number` varchar(50) NOT NULL,
  `customer_name` varchar(100) DEFAULT 'Walk-in Customer',
  `cashier` varchar(100) DEFAULT NULL,
  `payment_method` varchar(50) DEFAULT 'Cash',
  `amount_paid` decimal(10,2) NOT NULL,
  `change_amount` decimal(10,2) DEFAULT 0.00,
  `receipt_date` datetime NOT NULL,
  `cashier_name` varchar(100) DEFAULT 'Admin',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `receipts`
--

INSERT INTO `receipts` (`receipt_id`, `order_id`, `receipt_number`, `customer_name`, `cashier`, `payment_method`, `amount_paid`, `change_amount`, `receipt_date`, `cashier_name`, `created_at`) VALUES
(1, 3, 'RCP-20251201-00003', 'Walk-in Customer', NULL, 'Cash', 349.20, 0.00, '2025-12-01 22:39:52', 'Admin', '2025-12-01 15:39:52'),
(2, 4, 'RCP-20251201-00004', 'Walk-in Customer', 'jasmine1', 'Cash', 200.00, 15.70, '2025-12-01 23:03:16', 'Admin', '2025-12-01 16:03:16'),
(3, 5, 'R000005', 'Walk-in Customer', 'Ljc', 'Cash', 300.00, 10.00, '2025-12-05 09:36:39', 'Admin', '2025-12-05 02:36:39'),
(4, 6, 'R000006', 'Walk-in Customer', 'Ljc', 'Cash', 126.00, 0.00, '2025-12-05 09:45:30', 'Admin', '2025-12-05 02:45:30'),
(5, 7, 'R000007', 'Walk-in Customer', 'Ljc', 'Cash', 171.00, 0.00, '2025-12-05 09:48:43', 'Admin', '2025-12-05 02:48:43'),
(6, 8, 'R000008', 'Walk-in Customer', 'Ljc', 'Cash', 1683.00, 0.00, '2025-12-05 09:52:40', 'Admin', '2025-12-05 02:52:40'),
(7, 9, 'R000009', 'Walk-in Customer', 'Ljc', 'Cash', 145.50, 0.00, '2025-12-05 10:15:17', 'Admin', '2025-12-05 03:15:17'),
(8, 10, 'R000010', 'Walk-in Customer', 'Ljc', 'Cash', 145.50, 0.00, '2025-12-05 10:37:54', 'Admin', '2025-12-05 03:37:54'),
(9, 11, 'R000011', 'Walk-in Customer', 'jasmine1', 'Cash', 350.00, 10.50, '2025-12-07 15:15:27', 'Admin', '2025-12-07 08:15:27'),
(10, 12, 'R000012', 'Walk-in Customer', 'jasmine1', 'Cash', 480.00, 9.55, '2025-12-07 15:29:15', 'Admin', '2025-12-07 08:29:15'),
(11, 13, 'R000013', 'Walk-in Customer', 'jasmine1', 'Cash', 290.00, 13.55, '2025-12-07 15:31:12', 'Admin', '2025-12-07 08:31:12'),
(12, 14, 'R000014', 'Walk-in Customer', 'jasmine1', 'Cash', 250.00, 12.35, '2025-12-07 15:35:37', 'Admin', '2025-12-07 08:35:37'),
(13, 15, 'R000015', 'Walk-in Customer', 'jasmine1', 'Cash', 140.00, 4.20, '2025-12-07 15:44:31', 'Admin', '2025-12-07 08:44:31'),
(14, 16, 'R000016', 'Walk-in Customer', 'jasmine1', 'Cash', 190.00, 44.50, '2025-12-07 15:48:40', 'Admin', '2025-12-07 08:48:40'),
(15, 17, 'R000017', 'Walk-in Customer', 'jasmine1', 'Cash', 160.00, 10.00, '2025-12-07 16:00:32', 'Admin', '2025-12-07 09:00:32'),
(16, 18, 'R000018', 'Walk-in Customer', 'jasmine1', 'Cash', 155.00, 9.50, '2025-12-07 16:02:18', 'Admin', '2025-12-07 09:02:18'),
(17, 19, 'R000019', 'Walk-in Customer', 'Ljc', 'Cash', 130.00, 10.00, '2025-12-07 16:06:51', 'Admin', '2025-12-07 09:06:51'),
(18, 20, 'R000020', 'Walk-in Customer', 'admin', 'Cash', 150.00, 4.50, '2025-12-07 16:11:13', 'Admin', '2025-12-07 09:11:13'),
(19, 21, 'R000021', 'Walk-in Customer', 'admin', 'Cash', 160.00, 20.00, '2025-12-07 16:16:44', 'Admin', '2025-12-07 09:16:44'),
(20, 22, 'R000022', 'Walk-in Customer', 'jasmine1', 'Cash', 350.00, 29.90, '2025-12-07 16:18:34', 'Admin', '2025-12-07 09:18:34'),
(21, 23, 'R000023', 'Walk-in Customer', 'jasmine1', 'Cash', 400.00, 41.10, '2025-12-07 22:01:37', 'Admin', '2025-12-07 15:01:37'),
(22, 24, 'R000024', 'Walk-in Customer', 'jasmine1', 'Cash', 460.00, 4.10, '2025-12-09 07:48:54', 'Admin', '2025-12-09 00:48:54'),
(23, 25, 'R000025', 'Walk-in Customer', 'jasmine1', 'Cash', 180.00, 5.40, '2025-12-09 08:11:32', 'Admin', '2025-12-09 01:11:32'),
(24, 26, 'R000026', 'Walk-in Customer', 'jasmine1', 'Cash', 280.00, 8.40, '2025-12-09 08:12:21', 'Admin', '2025-12-09 01:12:21'),
(25, 27, 'R000027', 'Walk-in Customer', 'jasmine1', 'Cash', 280.00, 18.10, '2025-12-09 08:21:57', 'Admin', '2025-12-09 01:21:57'),
(26, 28, 'R000028', 'Walk-in Customer', 'jasmine1', 'Cash', 100.00, 12.70, '2025-12-09 08:22:32', 'Admin', '2025-12-09 01:22:32'),
(27, 29, 'R000029', 'Walk-in Customer', 'jasmine1', 'Cash', 190.00, 5.70, '2025-12-09 08:30:34', 'Admin', '2025-12-09 01:30:34'),
(28, 30, 'R000030', 'Walk-in Customer', 'mk', 'Cash', 170.00, 14.80, '2025-12-09 08:49:50', 'Admin', '2025-12-09 01:49:50'),
(29, 31, 'R000031', 'Walk-in Customer', 'jasmine1', 'Cash', 150.00, 5.00, '2025-12-09 21:10:46', 'Admin', '2025-12-09 14:10:46'),
(30, 32, 'R000032', 'Walk-in Customer', 'jasmine1', 'Cash', 1000.00, 50.00, '2025-12-09 21:12:49', 'Admin', '2025-12-09 14:12:49'),
(31, 33, 'R000033', 'Walk-in Customer', 'jasmine1', 'Cash', 280.00, 14.00, '2025-12-10 08:56:37', 'Admin', '2025-12-10 01:56:37'),
(32, 34, 'R000034', 'Walk-in Customer', 'jasmine1', 'Cash', 150.00, 4.50, '2025-12-10 09:10:54', 'Admin', '2025-12-10 02:10:54'),
(33, 35, 'R000035', 'Walk-in Customer', 'Ljc', 'Cash', 500.40, 93.00, '2025-12-10 13:13:36', 'Admin', '2025-12-10 06:13:36'),
(34, 36, 'R000036', 'Walk-in Customer', 'Ljc', 'Cash', 145.50, 0.00, '2025-12-10 13:24:01', 'Admin', '2025-12-10 06:24:01'),
(35, 37, 'R000037', 'Walk-in Customer', 'Ljc', 'Cash', 145.50, 0.00, '2025-12-10 13:27:36', 'Admin', '2025-12-10 06:27:36'),
(36, 38, 'R000038', 'Walk-in Customer', 'Ljc', 'Cash', 145.50, 0.00, '2025-12-10 13:29:21', 'Admin', '2025-12-10 06:29:21'),
(37, 39, 'R000039', 'Walk-in Customer', 'Ljc', 'Cash', 135.80, 0.00, '2025-12-10 13:34:35', 'Admin', '2025-12-10 06:34:35'),
(38, 40, 'R000040', 'Walk-in Customer', 'Ljc', 'Cash', 135.80, 0.00, '2025-12-10 13:35:25', 'Admin', '2025-12-10 06:35:25'),
(39, 41, 'R000041', 'Walk-in Customer', 'jasmine1', 'Cash', 150.00, 4.50, '2025-12-14 21:44:58', 'Admin', '2025-12-14 14:44:58'),
(40, 42, 'R000042', 'Walk-in Customer', 'jasmine1', 'Cash', 190.00, 5.70, '2025-12-14 21:50:06', 'Admin', '2025-12-14 14:50:06'),
(41, 43, 'R000043', 'Walk-in Customer', 'jasmine1', 'Cash', 150.00, 4.50, '2025-12-14 21:51:54', 'Admin', '2025-12-14 14:51:54'),
(42, 44, 'R000044', 'Walk-in Customer', 'jasmine1', 'Cash', 130.00, 3.90, '2025-12-14 21:56:00', 'Admin', '2025-12-14 14:56:00'),
(43, 45, 'R000045', 'Walk-in Customer', 'jasmine1', 'Cash', 180.00, 5.40, '2025-12-14 22:23:38', 'Admin', '2025-12-14 15:23:38'),
(44, 46, 'R000046', 'Walk-in Customer', 'jasmine1', 'Cash', 100.00, 17.55, '2025-12-14 23:26:57', 'Admin', '2025-12-14 16:26:57'),
(45, 47, 'R000047', 'Walk-in Customer', 'jasmine1', 'Cash', 100.00, 17.55, '2025-12-16 00:11:44', 'Admin', '2025-12-15 17:11:44'),
(46, 48, 'R000048', 'Walk-in Customer', 'jasmine1', 'Cash', 150.00, 23.90, '2025-12-16 08:23:00', 'Admin', '2025-12-16 01:23:00'),
(47, 49, 'R000049', 'Walk-in Customer', 'jasmine1', 'Cash', 100.00, 3.00, '2025-12-16 09:07:51', 'Admin', '2025-12-16 02:07:51'),
(48, 50, 'R000050', 'Walk-in Customer', 'jasmine1', 'Cash', 150.00, 5.00, '2025-12-16 09:09:30', 'Admin', '2025-12-16 02:09:30'),
(49, 51, 'R000051', 'Walk-in Customer', 'jasmine1', 'Cash', 100.00, 10.00, '2025-12-16 09:15:43', 'Admin', '2025-12-16 02:15:43'),
(50, 52, 'R000052', 'Walk-in Customer', 'jasmine1', 'Cash', 140.00, 4.20, '2025-12-16 09:17:21', 'Admin', '2025-12-16 02:17:21'),
(51, 53, 'R000053', 'Walk-in Customer', 'jasmine1', 'Cash', 140.00, 4.20, '2025-12-16 09:18:43', 'Admin', '2025-12-16 02:18:44'),
(52, 54, 'R000054', 'Walk-in Customer', 'jasmine1', 'Cash', 120.00, 3.60, '2025-12-16 09:20:50', 'Admin', '2025-12-16 02:20:50'),
(53, 55, 'R000055', 'Walk-in Customer', 'jasmine1', 'Cash', 80.00, 5.00, '2025-12-16 09:23:42', 'Admin', '2025-12-16 02:23:42'),
(54, 56, 'R000056', 'Walk-in Customer', 'jasmine1', 'Cash', 130.00, 8.75, '2025-12-16 09:25:13', 'Admin', '2025-12-16 02:25:13'),
(55, 57, 'R000057', 'Walk-in Customer', 'jasmine1', 'Cash', 140.00, 13.90, '2025-12-16 09:26:02', 'Admin', '2025-12-16 02:26:02'),
(56, 58, 'R000058', 'Walk-in Customer', 'jasmine1', 'Cash', 135.00, 4.05, '2025-12-16 09:26:56', 'Admin', '2025-12-16 02:26:56'),
(57, 59, 'R000059', 'Walk-in Customer', 'jasmine1', 'Cash', 115.00, 5.00, '2025-12-16 09:27:55', 'Admin', '2025-12-16 02:27:55'),
(58, 60, 'R000060', 'Walk-in Customer', 'jasmine1', 'Cash', 95.00, 5.00, '2025-12-16 09:29:57', 'Admin', '2025-12-16 02:29:57'),
(59, 61, 'R000061', 'Walk-in Customer', 'jasmine1', 'Cash', 90.00, 2.70, '2025-12-16 09:32:02', 'Admin', '2025-12-16 02:32:02'),
(60, 62, 'R000062', 'Walk-in Customer', 'jasmine1', 'Cash', 125.00, 5.00, '2025-12-16 09:33:30', 'Admin', '2025-12-16 02:33:30'),
(61, 63, 'R000063', 'Walk-in Customer', 'jasmine1', 'Cash', 130.00, 5.00, '2025-12-16 09:34:44', 'Admin', '2025-12-16 02:34:44'),
(62, 64, 'R000064', 'Walk-in Customer', 'jasmine1', 'Cash', 140.00, 4.20, '2025-12-16 09:35:38', 'Admin', '2025-12-16 02:35:38'),
(63, 65, 'R000065', 'Walk-in Customer', 'jasmine1', 'Cash', 120.00, 5.00, '2025-12-16 09:36:44', 'Admin', '2025-12-16 02:36:44'),
(64, 66, 'R000066', 'Walk-in Customer', 'jasmine1', 'Cash', 100.00, 1.00, '2025-12-16 09:38:03', 'Admin', '2025-12-16 02:38:03'),
(65, 67, 'R000067', 'Walk-in Customer', 'jasmine1', 'Cash', 100.00, 3.00, '2025-12-16 09:40:03', 'Admin', '2025-12-16 02:40:03'),
(66, 68, 'R000068', 'Walk-in Customer', 'jasmine1', 'Cash', 130.00, 8.75, '2025-12-16 09:43:32', 'Admin', '2025-12-16 02:43:32'),
(67, 69, 'R000069', 'Walk-in Customer', 'jasmine1', 'Cash', 150.00, 14.20, '2025-12-16 09:45:57', 'Admin', '2025-12-16 02:45:57'),
(68, 70, 'R000070', 'Walk-in Customer', 'jasmine1', 'Cash', 120.00, 5.00, '2025-12-16 09:47:40', 'Admin', '2025-12-16 02:47:40'),
(69, 71, 'R000071', 'Walk-in Customer', 'jasmine1', 'Cash', 125.00, 3.75, '2025-12-16 09:51:57', 'Admin', '2025-12-16 02:51:57'),
(70, 72, 'R000072', 'Walk-in Customer', 'jasmine1', 'Cash', 180.00, 1.80, '2025-12-16 09:53:29', 'Admin', '2025-12-16 02:53:29'),
(71, 73, 'R000073', 'Walk-in Customer', 'jasmine1', 'Cash', 65.00, 1.95, '2025-12-16 09:57:35', 'Admin', '2025-12-16 02:57:35'),
(72, 74, 'R000074', 'Walk-in Customer', 'jasmine1', 'Cash', 120.00, 13.30, '2025-12-16 09:59:47', 'Admin', '2025-12-16 02:59:47'),
(73, 75, 'R000075', 'Walk-in Customer', 'jasmine1', 'Cash', 140.00, 9.05, '2025-12-16 10:01:02', 'Admin', '2025-12-16 03:01:02'),
(74, 76, 'R000076', 'Walk-in Customer', 'admin', 'Cash', 70.00, 6.95, '2025-12-16 19:45:23', 'Admin', '2025-12-16 12:45:23'),
(75, 77, 'R000077', 'Walk-in Customer', 'Ljc', 'Cash', 184.30, 0.00, '2025-12-16 22:15:02', 'Admin', '2025-12-16 15:15:02'),
(76, 78, 'R000078', 'Walk-in Customer', 'jasmine1', 'Cash', 126.10, 0.00, '2025-12-16 22:18:13', 'Admin', '2025-12-16 15:18:13'),
(77, 79, 'R000079', 'Walk-in Customer', 'jasmine1', 'Cash', 155.20, 0.00, '2025-12-16 22:18:37', 'Admin', '2025-12-16 15:18:37'),
(78, 80, 'RCP-20251216-00080', 'Walk-in Customer', 'jasmine1', 'Cash', 82.45, 0.00, '2025-12-16 22:59:30', 'Admin', '2025-12-16 15:59:30'),
(79, 81, 'RCP-20251216-00081', 'Walk-in Customer', 'jasmine1', 'Cash', 116.40, 0.00, '2025-12-16 23:02:04', 'Admin', '2025-12-16 16:02:04'),
(80, 82, 'RCP-20251216-00082', 'Walk-in Customer', 'jasmine1', 'Cash', 140.00, 4.20, '2025-12-16 23:05:11', 'Admin', '2025-12-16 16:05:11'),
(81, 83, 'RCP-20251216-00083', 'Walk-in Customer', 'jasmine1', 'Cash', 116.40, 0.00, '2025-12-16 23:10:05', 'Admin', '2025-12-16 16:10:05'),
(82, 84, 'RCP-20251216-00084', 'Walk-in Customer', 'jasmine1', 'Cash', 150.00, 14.20, '2025-12-16 23:11:53', 'Admin', '2025-12-16 16:11:53'),
(83, 85, 'RCP-20251216-00085', 'Walk-in Customer', 'jasmine1', 'Cash', 170.00, 5.10, '2025-12-16 23:14:27', 'Admin', '2025-12-16 16:14:27'),
(84, 86, 'RCP-20251216-00086', 'Walk-in Customer', 'jasmine1', 'Cash', 120.00, 3.60, '2025-12-16 23:16:41', 'Admin', '2025-12-16 16:16:41');

-- --------------------------------------------------------

--
-- Table structure for table `stock_movements`
--

CREATE TABLE `stock_movements` (
  `movement_id` int(11) NOT NULL,
  `product_id` int(11) NOT NULL,
  `movement_type` enum('IN','OUT','ADJUSTMENT') NOT NULL,
  `quantity` int(11) NOT NULL,
  `previous_stock` int(11) NOT NULL,
  `new_stock` int(11) NOT NULL,
  `reference_type` varchar(50) DEFAULT NULL,
  `reference_id` int(11) DEFAULT NULL,
  `notes` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `stock_movements`
--

INSERT INTO `stock_movements` (`movement_id`, `product_id`, `movement_type`, `quantity`, `previous_stock`, `new_stock`, `reference_type`, `reference_id`, `notes`, `created_at`) VALUES
(1, 10, 'OUT', 1, 50, 49, 'SALE', 31, '[jasmine1] Sold 1 units of Es. Con Panna in Order #31', '2025-12-09 14:10:46'),
(2, 6, 'IN', 2, 50, 52, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-09 14:11:02'),
(3, 7, 'IN', 3, 49, 52, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-09 14:12:12'),
(4, 7, 'OUT', 5, 52, 47, 'SALE', 32, '[jasmine1] Sold 5 units of Affogato in Order #32', '2025-12-09 14:12:49'),
(5, 9, 'OUT', 1, 50, 49, 'SALE', 33, '[jasmine1] Sold 1 units of Caramel Macchiato in Order #33', '2025-12-10 01:56:37'),
(6, 46, 'OUT', 1, 29, 28, 'SALE', 33, '[jasmine1] Sold 1 units of Banana Bread in Order #33', '2025-12-10 01:56:37'),
(7, 23, 'OUT', 1, 100, 99, 'SALE', 33, '[jasmine1] Sold 1 units of Bottled Water in Order #33', '2025-12-10 01:56:37'),
(8, 3, 'OUT', 1, 50, 49, 'SALE', 34, '[jasmine1] Sold 1 units of Latte in Order #34', '2025-12-10 02:10:54'),
(9, 4, 'OUT', 1, 50, 49, 'SALE', 35, '[Ljc] Sold 1 units of Caramel Latte in Order #35', '2025-12-10 06:13:36'),
(10, 27, 'OUT', 1, 48, 47, 'SALE', 35, '[Ljc] Sold 1 units of Avocado Shake in Order #35', '2025-12-10 06:13:36'),
(11, 55, 'OUT', 1, 24, 23, 'SALE', 35, '[Ljc] Sold 1 units of Red Velvet Cupcake in Order #35', '2025-12-10 06:13:36'),
(12, 17, 'IN', 3, 50, 53, 'RESTOCK', NULL, '[Ljc] Manual restock via Stock Management', '2025-12-10 06:15:22'),
(13, 3, 'OUT', 1, 49, 48, 'SALE', 36, '[Ljc] Sold 1 units of Latte in Order #36', '2025-12-10 06:24:01'),
(14, 3, 'OUT', 1, 48, 47, 'SALE', 37, '[Ljc] Sold 1 units of Latte in Order #37', '2025-12-10 06:27:36'),
(15, 3, 'OUT', 1, 47, 46, 'SALE', 38, '[Ljc] Sold 1 units of Latte in Order #38', '2025-12-10 06:29:21'),
(16, 2, 'OUT', 1, 50, 49, 'SALE', 39, '[Ljc] Sold 1 units of Espresso in Order #39', '2025-12-10 06:34:35'),
(17, 2, 'OUT', 1, 49, 48, 'SALE', 40, '[Ljc] Sold 1 units of Espresso in Order #40', '2025-12-10 06:35:25'),
(18, 3, 'OUT', 1, 46, 45, 'SALE', 41, '[jasmine1] Sold 1 units of Latte in Order #41', '2025-12-14 14:44:58'),
(19, 7, 'OUT', 1, 47, 46, 'SALE', 42, '[jasmine1] Sold 1 units of Affogato in Order #42', '2025-12-14 14:50:06'),
(20, 3, 'OUT', 1, 45, 44, 'SALE', 43, '[jasmine1] Sold 1 units of Latte in Order #43', '2025-12-14 14:51:54'),
(21, 3, 'IN', 1, 44, 45, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-14 14:52:41'),
(22, 1, 'OUT', 1, 50, 49, 'SALE', 44, '[jasmine1] Sold 1 units of Mocha in Order #44', '2025-12-14 14:56:00'),
(23, 3, 'IN', 1, 45, 46, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-14 14:56:08'),
(24, 4, 'IN', 1, 49, 50, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-14 14:58:34'),
(25, 10, 'IN', 1, 49, 50, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-14 15:00:18'),
(26, 6, 'OUT', 1, 52, 51, 'SALE', 45, '[jasmine1] Sold 1 units of Irish Coffee in Order #45', '2025-12-14 15:23:38'),
(27, 3, 'IN', 1, 46, 47, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-14 15:23:45'),
(28, 8, 'OUT', 1, 50, 49, 'SALE', 46, '[jasmine1] Sold 1 units of Brewed Coffee in Order #46', '2025-12-14 16:26:57'),
(29, 8, 'OUT', 1, 49, 48, 'SALE', 47, '[jasmine1] Sold 1 units of Brewed Coffee in Order #47', '2025-12-15 17:11:44'),
(30, 28, 'OUT', 1, 50, 49, 'SALE', 48, '[jasmine1] Sold 1 units of Banana Shake in Order #48', '2025-12-16 01:23:00'),
(31, 63, 'IN', 10, 0, 10, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-16 01:54:32'),
(32, 62, 'IN', 10, 0, 10, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-16 01:54:41'),
(33, 61, 'IN', 10, 0, 10, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-16 01:54:53'),
(34, 13, 'OUT', 1, 50, 49, 'SALE', 49, '[jasmine1] Sold 1 units of Hot Americano in Order #49', '2025-12-16 02:07:51'),
(35, 10, 'OUT', 1, 50, 49, 'SALE', 50, '[jasmine1] Sold 1 units of Es. Con Panna in Order #50', '2025-12-16 02:09:30'),
(36, 33, 'OUT', 1, 50, 49, 'SALE', 51, '[jasmine1] Sold 1 units of Green Tea in Order #51', '2025-12-16 02:15:43'),
(37, 16, 'OUT', 1, 50, 49, 'SALE', 52, '[jasmine1] Sold 1 units of Macchiato in Order #52', '2025-12-16 02:17:21'),
(38, 9, 'OUT', 1, 49, 48, 'SALE', 53, '[jasmine1] Sold 1 units of Caramel Macchiato in Order #53', '2025-12-16 02:18:44'),
(39, 40, 'OUT', 1, 50, 49, 'SALE', 54, '[jasmine1] Sold 1 units of Hot Chocolate in Order #54', '2025-12-16 02:20:50'),
(40, 58, 'OUT', 1, 60, 59, 'SALE', 55, '[jasmine1] Sold 1 units of Chocolate Chip Cookie in Order #55', '2025-12-16 02:23:42'),
(41, 49, 'OUT', 1, 20, 19, 'SALE', 56, '[jasmine1] Sold 1 units of Carrot Cake in Order #56', '2025-12-16 02:25:13'),
(42, 47, 'OUT', 1, 20, 19, 'SALE', 57, '[jasmine1] Sold 1 units of Cheesecake Slice in Order #57', '2025-12-16 02:26:02'),
(43, 48, 'OUT', 1, 20, 19, 'SALE', 58, '[jasmine1] Sold 1 units of Chocolate Cheesecake in Order #58', '2025-12-16 02:26:56'),
(44, 45, 'OUT', 1, 30, 29, 'SALE', 59, '[jasmine1] Sold 1 units of Cinnamon Roll in Order #59', '2025-12-16 02:27:55'),
(45, 59, 'OUT', 1, 40, 39, 'SALE', 60, '[jasmine1] Sold 1 units of Macaron in Order #60', '2025-12-16 02:29:57'),
(46, 46, 'OUT', 1, 28, 27, 'SALE', 61, '[jasmine1] Sold 1 units of Banana Bread in Order #61', '2025-12-16 02:32:02'),
(47, 50, 'OUT', 1, 20, 19, 'SALE', 62, '[jasmine1] Sold 1 units of Apple Pie in Order #62', '2025-12-16 02:33:30'),
(48, 14, 'OUT', 1, 50, 49, 'SALE', 63, '[jasmine1] Sold 1 units of Iced Latte in Order #63', '2025-12-16 02:34:44'),
(49, 16, 'OUT', 1, 49, 48, 'SALE', 64, '[jasmine1] Sold 1 units of Macchiato in Order #64', '2025-12-16 02:35:38'),
(50, 35, 'OUT', 1, 50, 49, 'SALE', 65, '[jasmine1] Sold 1 units of Thai Iced Tea in Order #65', '2025-12-16 02:36:44'),
(51, 13, 'OUT', 1, 49, 48, 'SALE', 66, '[jasmine1] Sold 1 units of Hot Americano in Order #66', '2025-12-16 02:38:03'),
(52, 13, 'OUT', 1, 48, 47, 'SALE', 67, '[jasmine1] Sold 1 units of Hot Americano in Order #67', '2025-12-16 02:40:03'),
(53, 11, 'OUT', 1, 50, 49, 'SALE', 68, '[jasmine1] Sold 1 units of Flat White in Order #68', '2025-12-16 02:43:32'),
(54, 2, 'OUT', 1, 48, 47, 'SALE', 69, '[jasmine1] Sold 1 units of Espresso in Order #69', '2025-12-16 02:45:57'),
(55, 21, 'OUT', 1, 50, 49, 'SALE', 70, '[jasmine1] Sold 1 units of Apple Juice in Order #70', '2025-12-16 02:47:40'),
(56, 25, 'OUT', 1, 50, 49, 'SALE', 71, '[jasmine1] Sold 1 units of Iced Chocolate in Order #71', '2025-12-16 02:51:57'),
(57, 6, 'OUT', 1, 51, 50, 'SALE', 72, '[jasmine1] Sold 1 units of Irish Coffee in Order #72', '2025-12-16 02:53:29'),
(58, 57, 'OUT', 1, 60, 59, 'SALE', 73, '[jasmine1] Sold 1 units of Butter Cookie in Order #73', '2025-12-16 02:57:35'),
(59, 15, 'OUT', 1, 50, 49, 'SALE', 74, '[jasmine1] Sold 1 units of Iced Americano in Order #74', '2025-12-16 02:59:47'),
(60, 39, 'OUT', 1, 50, 49, 'SALE', 75, '[jasmine1] Sold 1 units of Matcha Latte in Order #75', '2025-12-16 03:01:02'),
(61, 63, 'OUT', 1, 10, 9, 'SALE', 76, '[admin] Sold 1 units of Blue Lemonade in Order #76', '2025-12-16 12:45:23'),
(62, 8, 'IN', 1, 48, 49, 'RESTOCK', NULL, '[Ljc] Manual restock via Stock Management', '2025-12-16 14:32:32'),
(63, 7, 'OUT', 1, 46, 45, 'SALE', 77, '[Ljc] Sold 1 units of Affogato in Order #77', '2025-12-16 15:15:02'),
(64, 7, 'IN', 1, 45, 46, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-16 15:17:52'),
(65, 1, 'OUT', 1, 49, 48, 'SALE', 78, '[jasmine1] Sold 1 units of Mocha in Order #78', '2025-12-16 15:18:13'),
(66, 19, 'OUT', 1, 50, 49, 'SALE', 79, '[jasmine1] Sold 1 units of White Choco Mocha in Order #79', '2025-12-16 15:18:37'),
(67, 8, 'OUT', 1, 49, 48, 'SALE', 80, '[jasmine1] Sold 1 units in Order #80', '2025-12-16 15:59:30'),
(68, 20, 'OUT', 1, 47, 46, 'SALE', 81, '[jasmine1] Sold 1 units in Order #81', '2025-12-16 16:02:04'),
(69, 9, 'OUT', 1, 48, 47, 'SALE', 82, '[jasmine1] Sold 1 units in Order #82', '2025-12-16 16:05:11'),
(70, 20, 'OUT', 1, 46, 45, 'SALE', 83, '[jasmine1] Sold 1 units in Order #83', '2025-12-16 16:10:05'),
(71, 9, 'OUT', 1, 47, 46, 'SALE', 84, '[jasmine1] Sold 1 units in Order #84', '2025-12-16 16:11:53'),
(72, 5, 'OUT', 1, 50, 49, 'SALE', 85, '[jasmine1] Sold 1 units in Order #85', '2025-12-16 16:14:27'),
(73, 20, 'OUT', 1, 45, 44, 'SALE', 86, '[jasmine1] Sold 1 units in Order #86', '2025-12-16 16:16:41'),
(74, 7, 'IN', 1, 46, 47, 'RESTOCK', NULL, '[jasmine1] Manual restock via Stock Management', '2025-12-16 16:17:04');

-- --------------------------------------------------------

--
-- Structure for view `low_stock_products`
--
DROP TABLE IF EXISTS `low_stock_products`;

CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `low_stock_products`  AS SELECT `products`.`product_id` AS `product_id`, `products`.`name` AS `name`, `products`.`category` AS `category`, `products`.`stock_quantity` AS `stock_quantity`, `products`.`min_stock_level` AS `min_stock_level`, `products`.`min_stock_level`- `products`.`stock_quantity` AS `needed_quantity` FROM `products` WHERE `products`.`stock_quantity` <= `products`.`min_stock_level` AND `products`.`is_active` = 1 ORDER BY `products`.`stock_quantity` ASC ;

-- --------------------------------------------------------

--
-- Structure for view `product_sales_stats`
--
DROP TABLE IF EXISTS `product_sales_stats`;

CREATE ALGORITHM=UNDEFINED DEFINER=`root`@`localhost` SQL SECURITY DEFINER VIEW `product_sales_stats`  AS SELECT `p`.`product_id` AS `product_id`, `p`.`name` AS `name`, `p`.`category` AS `category`, count(`oi`.`item_id`) AS `total_orders`, sum(`oi`.`quantity`) AS `total_quantity_sold`, sum(`oi`.`quantity` * `oi`.`unit_price`) AS `total_revenue` FROM (`products` `p` left join `order_items` `oi` on(`p`.`product_id` = `oi`.`product_id`)) GROUP BY `p`.`product_id`, `p`.`name`, `p`.`category` ;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `cashiers`
--
ALTER TABLE `cashiers`
  ADD PRIMARY KEY (`cashier_id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`order_id`);

--
-- Indexes for table `order_items`
--
ALTER TABLE `order_items`
  ADD PRIMARY KEY (`item_id`),
  ADD KEY `order_id` (`order_id`),
  ADD KEY `product_id` (`product_id`);

--
-- Indexes for table `products`
--
ALTER TABLE `products`
  ADD PRIMARY KEY (`product_id`);

--
-- Indexes for table `receipts`
--
ALTER TABLE `receipts`
  ADD PRIMARY KEY (`receipt_id`),
  ADD UNIQUE KEY `receipt_number` (`receipt_number`),
  ADD KEY `order_id` (`order_id`);

--
-- Indexes for table `stock_movements`
--
ALTER TABLE `stock_movements`
  ADD PRIMARY KEY (`movement_id`),
  ADD KEY `idx_product_movement` (`product_id`),
  ADD KEY `idx_created_at` (`created_at`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `cashiers`
--
ALTER TABLE `cashiers`
  MODIFY `cashier_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `orders`
--
ALTER TABLE `orders`
  MODIFY `order_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=87;

--
-- AUTO_INCREMENT for table `order_items`
--
ALTER TABLE `order_items`
  MODIFY `item_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=93;

--
-- AUTO_INCREMENT for table `products`
--
ALTER TABLE `products`
  MODIFY `product_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=66;

--
-- AUTO_INCREMENT for table `receipts`
--
ALTER TABLE `receipts`
  MODIFY `receipt_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=85;

--
-- AUTO_INCREMENT for table `stock_movements`
--
ALTER TABLE `stock_movements`
  MODIFY `movement_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=75;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `order_items`
--
ALTER TABLE `order_items`
  ADD CONSTRAINT `order_items_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`order_id`),
  ADD CONSTRAINT `order_items_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `products` (`product_id`);

--
-- Constraints for table `receipts`
--
ALTER TABLE `receipts`
  ADD CONSTRAINT `receipts_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `orders` (`order_id`);

--
-- Constraints for table `stock_movements`
--
ALTER TABLE `stock_movements`
  ADD CONSTRAINT `stock_movements_ibfk_1` FOREIGN KEY (`product_id`) REFERENCES `products` (`product_id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
