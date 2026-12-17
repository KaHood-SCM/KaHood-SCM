-- KaHood Tracker - Initial Dataset (KH-DB-001)
-- Historical development and testing data from the original application.
-- KaHood Tracker was never used in production. Logins are demo-only replacements.
-- Import after database/schema.sql.
-- The payment QR row (kahoodtracker_qr) is omitted because qr.webp is not versioned.

START TRANSACTION;

INSERT INTO `kahoodtracker_admin` (`id`, `admin`, `password`) VALUES
(1, 'demo_admin', 'demo-admin-only');

-- Cashiers and stores reference each other. Only the first insert needs the bypass.
SET @previous_fk_checks = @@SESSION.foreign_key_checks;
SET SESSION FOREIGN_KEY_CHECKS = 0;
INSERT INTO `kahoodtracker_cashier` (`storeID`, `userID`, `userName`, `password`) VALUES
(1, 1, 'cashier1@example.com', 'demo-cashier-only'),
(5, 5, 'cashier2@example.com', 'demo-cashier-only'),
(6, 6, 'cashier3@example.com', 'demo-cashier-only');
SET SESSION FOREIGN_KEY_CHECKS = @previous_fk_checks;

INSERT INTO `kahoodtracker_store` (`id`, `storeName`, `storeID`, `aboutStore`, `image_name`, `open_close`, `time_open`, `time_close`) VALUES
(1, 'Sakenah Nasi Kukus', 1, 'Sakenah Nasi Kukus di sisimu', 'question-mark-emoji-by-twitter.png', 'Open', '08:00', '20:00'),
(2, 'Abuya Cafea', 5, 'This is Abuya Cafe! Welcome!', 'WhatsApp Image 2022-11-29 at 10.17.31 AM.jpeg', 'Closed', '10:00', '13:00'),
(3, 'Water Station', 6, 'The Water Station', 'WhatsApp Image 2022-11-29 at 10.17.31 AM.jpeg', 'Closed', '09:00', '14:00');

INSERT INTO `kahoodtracker_food` (`id`, `storeID`, `food`, `foodDesc`, `price`) VALUES
(1, 5, 'Nasi Lemak', 2, 1.50),
(2, 1, 'Ayam Bakar Special', 7, 12.00),
(3, 5, 'Nasi Ayam', 5, 4.50),
(4, 6, 'Air masak', 1, 1.00),
(14, 1, 'Nasi Kerabu', 4, 6.00),
(15, 1, 'Nasi Dagang', 4, 7.00),
(45, 1, 'Nasi Lemak', 1, 1.50),
(47, 5, 'Nasi Ayam Cheese', 7, 7.50),
(48, 6, 'Oren Juice', 3, 2.00),
(49, 6, 'Teh Tarik', 1, 1.50),
(50, 6, 'Sirap Bandung', 3, 3.00),
(51, 1, 'Nasi Itik', 6, 9.00),
(52, 5, 'Burger', 6, 4.50);

INSERT INTO `kahoodtracker_order` (`id`, `storeID`, `orderID`, `food`, `price`, `qty`, `total`, `status`, `order_date`, `giveStar`, `foodETA`) VALUES
(36, 1, 1, 'Nasi Dagang', 7.00, 1, 7.00, 'Done', '2022-11-27 10:16:40', 5, 6),
(37, 1, 2, 'Nasi Lemak', 1.50, 2, 3.00, 'Done', '2022-11-27 10:17:43', 3, 2),
(38, 1, 3, 'Ayam Bakar Special', 12.00, 2, 24.00, 'Cancelled', '2022-11-27 10:15:33', 0, 24),
(39, 1, 4, 'Fish and Chip', 9.00, 3, 27.00, 'Cancelled', '2022-11-28 14:48:10', 0, 36),
(40, 1, 5, 'Nasi Dagang', 7.00, 2, 14.00, 'Done', '2025-12-21 04:36:58', 0, 12),
(41, 5, 1, 'Nasi Ayam Cheese', 7.50, 1, 7.50, 'Cancelled', '2022-11-27 10:20:42', 0, 7),
(42, 5, 2, 'Nasi Ayam', 4.50, 3, 13.50, 'Done', '2022-11-27 10:25:58', 4, 15),
(43, 5, 3, 'Nasi Lemak', 1.50, 3, 4.50, 'Cancelled', '2022-11-29 03:32:04', 5, 6),
(44, 6, 1, 'Air masak', 1.00, 1, 1.00, 'Done', '2022-11-27 11:44:32', 4, 1),
(45, 6, 2, 'Sirap Bandung', 3.00, 2, 6.00, 'Ordered', '2022-11-27 10:24:06', 0, 6),
(46, 5, 4, 'Nasi Ayam Cheese', 7.50, 2, 15.00, 'Ordered', '2022-11-27 10:40:44', 0, 14),
(47, 6, 3, 'Teh Tarik', 1.50, 2, 3.00, 'Ordered', '2022-11-27 11:32:55', 0, 2),
(48, 1, 6, 'Fish and Chip', 9.00, 2, 18.00, 'Done', '2022-11-27 12:19:10', 4, 24),
(49, 1, 7, 'Ayam Bakar Special', 12.00, 2, 24.00, 'Done', '2022-11-27 14:17:24', 5, 24),
(50, 1, 8, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Done', '2022-11-30 02:14:27', 5, 12),
(51, 1, 9, 'Nasi Kerabu', 6.00, 5, 30.00, 'Ordered', '2022-11-28 14:47:04', 0, 20),
(52, 1, 10, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Ordered', '2022-11-28 14:57:18', 0, 12),
(53, 1, 11, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Ordered', '2022-11-28 15:10:25', 0, 12),
(54, 1, 12, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Cancelled', '2022-12-06 20:34:01', 4, 12),
(55, 1, 13, 'Nasi Dagang', 7.00, 1, 7.00, 'Ordered', '2022-11-28 15:33:25', 0, 6),
(56, 1, 14, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Done', '2022-11-29 03:36:29', 0, 12),
(57, 5, 5, 'Nasi Lemak', 1.50, 1, 1.50, 'Ordered', '2022-11-29 01:08:48', 0, 2),
(58, 5, 6, 'Nasi Lemak', 1.50, 5, 7.50, 'Ordered', '2022-11-29 03:20:48', 0, 10),
(59, 5, 7, 'Nasi Ayam Cheese', 7.50, 30, 225.00, 'Done', '2022-11-29 03:26:39', 5, 210),
(60, 5, 8, 'Burger', 4.50, 1, 4.50, 'Ordered', '2022-11-29 03:33:12', 0, 6),
(61, 1, 15, 'Nasi Kerabu', 6.00, 2, 12.00, 'Cancelled', '2022-11-29 03:35:24', 0, 8),
(62, 5, 9, 'Burger', 4.50, 2, 9.00, 'Ordered', '2022-11-29 04:39:12', 0, 12),
(63, 1, 16, 'Nasi Itik', 9.00, 2, 18.00, 'Cancelled', '2026-01-15 08:46:52', 0, 12),
(64, 5, 10, 'Nasi Ayam', 4.50, 5, 22.50, 'Ordered', '2022-12-02 00:08:20', 0, 25),
(65, 1, 17, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Done', '2026-01-14 23:05:43', 4, 12),
(66, 1, 18, 'Nasi Dagang', 7.00, 1, 7.00, 'Done', '2026-01-14 23:33:14', 5, 6),
(67, 1, 19, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Ordered', '2026-01-14 22:55:05', 0, 7),
(68, 1, 20, 'Ayam Bakar Special', 12.00, 10, 120.00, 'Ordered', '2026-01-14 23:19:15', 0, 24),
(69, 1, 21, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Done', '2026-01-15 03:41:01', 0, 7),
(70, 1, 21, 'Nasi Kerabu', 6.00, 1, 6.00, 'Done', '2026-01-15 03:40:31', 0, 4),
(71, 1, 22, 'Nasi Itik', 9.00, 2, 18.00, 'Done', '2026-01-15 08:29:25', 0, 11),
(72, 1, 22, 'Nasi Lemak', 1.50, 1, 1.50, 'Done', '2026-01-15 03:40:12', 0, 1),
(73, 1, 23, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Done', '2026-01-15 08:37:13', 0, 7),
(74, 1, 23, 'Nasi Lemak', 1.50, 5, 7.50, 'Done', '2026-01-15 08:37:34', 0, 3),
(75, 1, 23, 'Nasi Kerabu', 6.00, 1, 6.00, 'Done', '2026-01-15 08:37:00', 0, 4),
(76, 1, 24, 'Ayam Bakar Special', 12.00, 1, 12.00, 'Done', '2026-01-15 08:34:36', 0, 7),
(77, 1, 24, 'Nasi Kerabu', 6.00, 1, 6.00, 'Done', '2026-01-15 08:34:45', 0, 4),
(78, 1, 24, 'Nasi Dagang', 7.00, 2, 14.00, 'Done', '2026-01-15 08:33:24', 0, 7);

COMMIT;
