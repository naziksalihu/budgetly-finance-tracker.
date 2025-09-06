-- phpMyAdmin SQL Dump
-- version 5.1.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Sep 06, 2025 at 10:07 PM
-- Server version: 10.4.19-MariaDB
-- PHP Version: 8.0.7

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `finance_tracker`
--

-- --------------------------------------------------------

--
-- Table structure for table `budgets`
--

CREATE TABLE `budgets` (
  `id` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `month` varchar(20) DEFAULT NULL,
  `income` decimal(14,2) DEFAULT NULL,
  `needs` decimal(14,2) DEFAULT NULL,
  `wants` decimal(14,2) DEFAULT NULL,
  `savings` decimal(14,2) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `budgets`
--

INSERT INTO `budgets` (`id`, `user_id`, `month`, `income`, `needs`, `wants`, `savings`) VALUES
(1, 1, '2025-09', '50000.00', '25000.00', '15000.00', '10000.00'),
(8, 8, '2025-09', '45000.00', '22500.00', '13500.00', '9000.00'),
(9, 9, '2025-09', '35000.00', '17500.00', '10500.00', '7000.00'),
(13, 2, '2025-09', '50000.00', '25000.00', '15000.00', '10000.00');

-- --------------------------------------------------------

--
-- Table structure for table `transactions`
--

CREATE TABLE `transactions` (
  `id` int(11) NOT NULL,
  `user_id` int(11) DEFAULT NULL,
  `date` date NOT NULL,
  `amount` decimal(14,2) NOT NULL,
  `description` text DEFAULT NULL,
  `category` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `transactions`
--

INSERT INTO `transactions` (`id`, `user_id`, `date`, `amount`, `description`, `category`) VALUES
(3, 1, '2025-09-03', '1200.00', 'Starbucks Coffee', 'Groceries'),
(4, 1, '2025-09-03', '100.00', 'Coffee', 'Groceries'),
(5, 1, '2025-09-03', '10000.00', 'rent', 'Rent'),
(7, 1, '2025-09-05', '200.00', 'milk', 'Groceries'),
(8, 1, '2025-09-05', '75.00', 'bus', 'Groceries'),
(9, 1, '2025-09-05', '10000.00', 'rent', 'Rent'),
(10, 1, '2025-09-05', '2000.00', 'class fee', 'Groceries'),
(11, 1, '2025-09-05', '1500.00', 'ceb', 'Utilities'),
(12, 1, '2025-09-05', '500.00', 'movie', 'Groceries'),
(13, 1, '2025-09-05', '300.00', 'netflix', 'Entertainment'),
(14, 1, '2025-09-05', '1500.00', 'kfc', 'Dining'),
(21, 8, '2025-09-05', '100.00', 'netflix', 'Entertainment'),
(24, 8, '2025-09-06', '10000.00', 'rent', 'Rent'),
(26, 9, '2025-09-06', '1000.00', 'milk', 'Groceries'),
(28, 2, '2025-09-06', '50.00', 'tea', 'Dining'),
(31, 2, '2025-09-06', '1000.00', 'ceb', 'Utilities'),
(32, 2, '2025-09-06', '500.00', 'netflix', 'Entertainment'),
(33, 2, '2025-09-06', '100.00', 'train', 'Transport'),
(36, 2, '2025-09-07', '2500.00', 'Keells Supermarket', 'Groceries'),
(37, 2, '2025-09-07', '1200.00', 'Netflix Subscription', 'Entertainment');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `email` varchar(255) NOT NULL,
  `password_hash` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `email`, `password_hash`) VALUES
(1, 'test@example.com', '$2b$12$UBoubSK.NI7W20awL/DLnOnqXkKDg62QV83jSleuupiufM99EbVnq'),
(2, 'nazik@gmail.com', '$2b$12$XKAOEtz5FHXpJGDxSUsrOu.yFtsJnp2.5p2WaAC4gwbLwzacGN.Am'),
(3, 'naziksalihu@gmail.com', '$2b$12$.J6ra/jOayCDtmNH2L8il.YHGP9rEW4H.diYnp4tkhwQMD0AIyfSa'),
(4, 'nazik1@gmail.com', '$2b$12$uBNtvTGPZEIkO3WLKQVMJO8PLJ19AS9YbySAEFkbYhO3sXl0Cb8I2'),
(5, 'admin@gmail.com', '$2b$12$sqTL3S5Em.P.UG9Sehg.auOO8XmzUxiEsSBWYAQovsXQTBTRAy4va'),
(6, 'nazik12@gmail.com', '$2b$12$YlOEXBmBNNWS3oj7K/9hreZNxbpWLgWgZCHQqiBbTsyYD/ikHKWWC'),
(7, 'nazikahd@gmail.com', '$2b$12$w.sCWHpuqrX1wdSB3B0qaOG4RzoWq/Fbl82KWJHsPL.nUsvnAOpm6'),
(8, 'raaef@gmail.com', '$2b$12$5jfHBBR59AXlWyuhwcZv4ejr4382pPTneBQnrGbSr2T6yB0xsPvcy'),
(9, 'nazik112@gmail.com', '$2b$12$qoMEdOoSnphoj3GomogQ5ORpElVH4tToGSG3/anEibzofKMRU7UKa');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `budgets`
--
ALTER TABLE `budgets`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `transactions`
--
ALTER TABLE `transactions`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `budgets`
--
ALTER TABLE `budgets`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- AUTO_INCREMENT for table `transactions`
--
ALTER TABLE `transactions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=38;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `budgets`
--
ALTER TABLE `budgets`
  ADD CONSTRAINT `budgets_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `transactions`
--
ALTER TABLE `transactions`
  ADD CONSTRAINT `transactions_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
