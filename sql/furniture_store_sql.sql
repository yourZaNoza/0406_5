-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Хост: 127.0.0.1
-- Время создания: Июн 01 2026 г., 22:05
-- Версия сервера: 10.4.32-MariaDB
-- Версия PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- База данных: ` furniture_store`
--

-- --------------------------------------------------------

--
-- Структура таблицы `categories`
--

CREATE TABLE `categories` (
  `id_category` int(11) NOT NULL,
  `name` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `categories`
--

INSERT INTO `categories` (`id_category`, `name`) VALUES
(2, 'Диван'),
(3, 'Обувница'),
(5, 'Полка'),
(1, 'Прихожая'),
(4, 'Пуф'),
(6, 'Стул');

-- --------------------------------------------------------

--
-- Структура таблицы `items`
--

CREATE TABLE `items` (
  `id_item` int(11) NOT NULL,
  `article` char(6) NOT NULL,
  `name` varchar(200) NOT NULL,
  `unit_name` varchar(3) NOT NULL,
  `price` decimal(5,2) NOT NULL,
  `id_supplier` int(11) NOT NULL,
  `id_manufacturer` int(11) NOT NULL,
  `id_category` int(11) NOT NULL,
  `discount_percent` decimal(2,2) DEFAULT NULL,
  `quantity` decimal(3,2) DEFAULT NULL,
  `description` text DEFAULT NULL,
  `photo_file` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `items`
--

INSERT INTO `items` (`id_item`, `article`, `name`, `unit_name`, `price`, `id_supplier`, `id_manufacturer`, `id_category`, `discount_percent`, `quantity`, `description`, `photo_file`) VALUES
(1, 'А112Т4', 'Прихожая Фаворит 1 1420х2056х352ммм Дуб Делано/Цемент Светлый SV-М 1 шт', 'шт.', 999.99, 1, 1, 1, 0.99, 0.00, 'Удивительно функциональная и практичная прихожая Фаворит 1, обладая характерными чертами Скандинавского стиля, выглядит эффектно и способна задать тон интерьеру дома, встречая вас и ваших гостей. ', '1.jpg'),
(2, 'G843H5', 'Прихожая в коридор Твист с зеркалом мебель со шкафами, 120х37х202 см', 'шт.', 999.99, 1, 2, 1, 0.99, 9.00, 'Этот стеллаж со шкафом в прихожую комнату станет отличным элементом для вашего интерьера. Мебель для дома обеспечивает удобное хранение перчаток, шапок, зонтов, сумок и других аксессуаров. ', '2.jpg'),
(3, 'D325D4', 'Угловой диван Кромма Инвуд Лайт, серый двухместный диван, Velutto 32', 'шт.', 999.99, 2, 3, 2, 0.99, 9.99, 'Угловой диван Инвуд Лайт 2 - стильный и комфортный диван подойдет для комнаты любого размера.', '3.jpg'),
(4, 'S432T5', 'Обувница RIDBERG, с вешалкой, стальная, 170x60x26 см, 5 полок, вместимость до 15 пар', 'шт.', 885.00, 2, 4, 3, 0.99, 9.99, 'Обувница Ridberg с 5 полками и вешалкой - идеальное решение для организации хранения обуви в прихожей или гардеробной. ', '4.jpg'),
(5, 'F325D4', 'Диван, Прямой диван, Диван-кровать Сити темно-коричневый. Квест-33', 'шт.', 999.99, 3, 3, 2, 0.99, 3.00, '\nПрямой диван-кровать Сити - это современное и функциональное решение для вашего дома.', '5.jpg'),
(6, 'G432G6', 'Пуф трансформер кровать раскладушка светло-коричневый велюр', 'шт.', 999.99, 4, 3, 4, 0.99, 3.00, 'Пуф трансформер 5в1 представляет собой уникальное сочетание функций, выступая в качестве пуфика, столика, кресла, шезлонга и дополнительного спального места. ', '6.jpg'),
(7, 'H542F5', 'Диван, Прямой диван, диван кровать, Рио симпл механизм Пантограф. Симпл-16', 'шт.', 999.99, 3, 3, 2, 0.99, 5.00, 'Диван Рио симпл от \"Золотое Руно\" - это сочетание комфорта, функциональности и стильного дизайна.', '7.jpg'),
(8, 'C346F5', 'Полка настенная ромб Лофт, черная, 40 см', 'шт.', 999.99, 4, 4, 5, 0.99, 4.00, 'Полочки для цветов в стиле лофт. Подойдут как для цветов, так и в качестве декоративного элемента. Полки подойдут для дома, офиса, кафе, ресторана. ?', '8.jpg'),
(9, 'F256G6', 'Стулья для кухни', 'шт.', 999.99, 4, 4, 6, 0.99, 2.00, 'Набор из четырех стульев в лофт-дизайне станет любимой мебелью для отдыха и подойдет для взрослых и детей. ', '9.jpg'),
(10, 'J532V5', 'Магнитная полка, для холодильника, металл, 3шт, универсальная, чёрная', 'шт.', 999.99, 4, 4, 5, 0.99, 6.00, 'Магнитная полка для холодильника - это удобный и практичный аксессуар, который поможет организовать пространство в вашем доме.', '10.jpg');

-- --------------------------------------------------------

--
-- Структура таблицы `manufacturers`
--

CREATE TABLE `manufacturers` (
  `id_manufacturer` int(11) NOT NULL,
  `name` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `manufacturers`
--

INSERT INTO `manufacturers` (`id_manufacturer`, `name`) VALUES
(4, 'RIDBERG'),
(1, 'SVМЕБЕЛЬ'),
(3, 'Инвуд'),
(2, 'Мебелони');

-- --------------------------------------------------------

--
-- Структура таблицы `orders`
--

CREATE TABLE `orders` (
  `id_order` int(11) NOT NULL,
  `article` varchar(255) NOT NULL,
  `order_date` date NOT NULL,
  `delivery_date` date NOT NULL,
  `id_store` int(11) NOT NULL,
  `id_user` int(11) NOT NULL,
  `delivery_code` int(3) NOT NULL,
  `id_status` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `orders`
--

INSERT INTO `orders` (`id_order`, `article`, `order_date`, `delivery_date`, `id_store`, `id_user`, `delivery_code`, `id_status`) VALUES
(1, 'А112Т4, 2, G843H5, 2', '0000-00-00', '0000-00-00', 1, 7, 901, 1),
(2, 'G843H5, 1, А112Т4, 1', '0000-00-00', '0000-00-00', 11, 8, 902, 1),
(3, 'D325D4, 10, S432T5, 10', '0000-00-00', '0000-00-00', 2, 9, 903, 1),
(4, 'F325D4, 5, D325D4, 4', '0000-00-00', '0000-00-00', 11, 10, 904, 2),
(5, 'G432G6, 20, H542F5, 20', '0000-00-00', '0000-00-00', 2, 7, 905, 2),
(6, 'А112Т4, 2, G843H5, 2', '0000-00-00', '0000-00-00', 15, 8, 906, 2),
(7, 'G843H5, 1, А112Т4, 1', '0000-00-00', '0000-00-00', 3, 9, 907, 2),
(8, 'D325D4, 10, S432T5, 10', '0000-00-00', '0000-00-00', 19, 10, 908, 1),
(9, 'F325D4, 5, D325D4, 4', '0000-00-00', '0000-00-00', 5, 7, 909, 1),
(10, 'G432G6, 20, H542F5, 20', '0000-00-00', '0000-00-00', 19, 8, 910, 1);

-- --------------------------------------------------------

--
-- Структура таблицы `orders_statuses`
--

CREATE TABLE `orders_statuses` (
  `id_status` int(11) NOT NULL,
  `status_text` varchar(15) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `orders_statuses`
--

INSERT INTO `orders_statuses` (`id_status`, `status_text`) VALUES
(2, 'Завершенный'),
(1, 'Новый');

-- --------------------------------------------------------

--
-- Структура таблицы `order_items`
--

CREATE TABLE `order_items` (
  `id_order_item` int(11) NOT NULL,
  `id_order` int(11) NOT NULL,
  `id_item` int(11) NOT NULL,
  `quantity` int(11) NOT NULL CHECK (`quantity` > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `order_items`
--

INSERT INTO `order_items` (`id_order_item`, `id_order`, `id_item`, `quantity`) VALUES
(1, 1, 1, 2),
(2, 1, 2, 2),
(3, 2, 2, 1),
(4, 2, 1, 1),
(5, 3, 3, 10),
(6, 3, 4, 10),
(7, 4, 5, 5),
(8, 4, 3, 4),
(9, 5, 6, 20),
(10, 5, 7, 2),
(11, 6, 1, 2),
(12, 6, 2, 2),
(13, 7, 2, 1),
(14, 7, 1, 1),
(15, 8, 3, 10),
(16, 8, 4, 10),
(17, 9, 5, 5),
(18, 9, 3, 4),
(19, 10, 6, 20),
(20, 10, 7, 2);

-- --------------------------------------------------------

--
-- Структура таблицы `roles`
--

CREATE TABLE `roles` (
  `id_role` int(11) NOT NULL,
  `name` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `roles`
--

INSERT INTO `roles` (`id_role`, `name`) VALUES
(3, 'Авторизованный пользователь'),
(1, 'Администратор'),
(4, 'Гость'),
(2, 'Менеджер');

-- --------------------------------------------------------

--
-- Структура таблицы `stores`
--

CREATE TABLE `stores` (
  `id_store` int(11) NOT NULL,
  `address` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `stores`
--

INSERT INTO `stores` (`id_store`, `address`) VALUES
(2, '125061, г. Лесной, ул. Подгорная, 8'),
(29, '125703, г. Лесной, ул. Партизанская, 49'),
(28, '125837, г. Лесной, ул. Шоссейная, 40'),
(36, '190949, г. Лесной, ул. Мичурина, 26'),
(24, '344288, г. Лесной, ул. Чехова, 1'),
(16, '394060, г.Лесной, ул. Фрунзе, 43'),
(26, '394242, г. Лесной, ул. Коммунистическая, 43'),
(21, '394782, г. Лесной, ул. Чехова, 3'),
(4, '400562, г. Лесной, ул. Зеленая, 32'),
(11, '410172, г. Лесной, ул. Северная, 13'),
(6, '410542, г. Лесной, ул. Светлая, 46'),
(17, '410661, г. Лесной, ул. Школьная, 50'),
(1, '420151, г. Лесной, ул. Вишневая, 32'),
(32, '426030, г. Лесной, ул. Маяковского, 44'),
(8, '443890, г. Лесной, ул. Коммунистическая, 1'),
(33, '450375, г. Лесной ул. Клубная, 44'),
(23, '450558, г. Лесной, ул. Набережная, 30'),
(20, '450983, г.Лесной, ул. Комсомольская, 26'),
(13, '454311, г.Лесной, ул. Новая, 19'),
(22, '603002, г. Лесной, ул. Дзержинского, 28'),
(15, '603036, г. Лесной, ул. Садовая, 4'),
(9, '603379, г. Лесной, ул. Спортивная, 46'),
(10, '603721, г. Лесной, ул. Гоголя, 41'),
(25, '614164, г.Лесной,  ул. Степная, 30'),
(5, '614510, г. Лесной, ул. Маяковского, 47'),
(12, '614611, г. Лесной, ул. Молодежная, 50'),
(31, '614753, г. Лесной, ул. Полевая, 35'),
(7, '620839, г. Лесной, ул. Цветочная, 8'),
(30, '625283, г. Лесной, ул. Победы, 46'),
(34, '625560, г. Лесной, ул. Некрасова, 12'),
(18, '625590, г. Лесной, ул. Коммунистическая, 20'),
(19, '625683, г. Лесной, ул. 8 Марта'),
(35, '630201, г. Лесной, ул. Комсомольская, 17'),
(3, '630370, г. Лесной, ул. Шоссейная, 24'),
(14, '660007, г.Лесной, ул. Октябрьская, 19'),
(27, '660540, г. Лесной, ул. Солнечная, 25');

-- --------------------------------------------------------

--
-- Структура таблицы `suppliers`
--

CREATE TABLE `suppliers` (
  `id_supplier` int(11) NOT NULL,
  `name` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `suppliers`
--

INSERT INTO `suppliers` (`id_supplier`, `name`) VALUES
(4, 'KRYLOVMANUFACTURA'),
(3, 'ЗолотоеРуно'),
(2, 'Кромма'),
(1, 'Стройландия');

-- --------------------------------------------------------

--
-- Структура таблицы `users`
--

CREATE TABLE `users` (
  `id_user` int(11) NOT NULL,
  `name` varchar(200) NOT NULL,
  `login` varchar(200) NOT NULL,
  `password` char(6) NOT NULL,
  `id_role` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Дамп данных таблицы `users`
--

INSERT INTO `users` (`id_user`, `name`, `login`, `password`, `id_role`) VALUES
(1, 'Никифорова Анна Семеновна', '94d5ous@gmail.com', 'uzWC67', 1),
(2, 'Стелина Евгения Петровна', 'uth4iz@mail.com', '2L6KZG', 1),
(3, 'Никифорова Весения Николаевна', '5d4zbu@tutanota.com', 'rwVDh9', 1),
(4, 'Сазонов Руслан Германович', 'ptec8ym@yahoo.com', 'LdNyos', 2),
(5, 'Одинцов Серафим Артёмович', '1qz4kw@mail.com', 'gynQMT', 2),
(6, 'Старикова Елена Павловна', '4np6se@mail.com', 'AtnDjr', 2),
(7, 'Степанов Михаил Артёмович', 'yzls62@outlook.com', 'JlFRCZ', 3),
(8, 'Михайлюк Анна Вячеславовна', '1diph5e@tutanota.com', '8ntwUp', 3),
(9, 'Ситдикова Елена Анатольевна', 'tjde7c@yahoo.com', 'YOyhfR', 3),
(10, 'Ворсин Петр Евгеньевич', 'wpmrc3do@tutanota.com', 'RSbvHv', 3);

--
-- Индексы сохранённых таблиц
--

--
-- Индексы таблицы `categories`
--
ALTER TABLE `categories`
  ADD PRIMARY KEY (`id_category`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Индексы таблицы `items`
--
ALTER TABLE `items`
  ADD PRIMARY KEY (`id_item`),
  ADD KEY `fk_items_1` (`id_supplier`),
  ADD KEY `fk_items_2` (`id_manufacturer`),
  ADD KEY `fk_items_3` (`id_category`);

--
-- Индексы таблицы `manufacturers`
--
ALTER TABLE `manufacturers`
  ADD PRIMARY KEY (`id_manufacturer`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Индексы таблицы `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`id_order`),
  ADD KEY `fk_orders_1` (`id_store`),
  ADD KEY `fk_orders_3` (`id_status`);

--
-- Индексы таблицы `orders_statuses`
--
ALTER TABLE `orders_statuses`
  ADD PRIMARY KEY (`id_status`),
  ADD UNIQUE KEY `status_text` (`status_text`);

--
-- Индексы таблицы `order_items`
--
ALTER TABLE `order_items`
  ADD PRIMARY KEY (`id_order_item`),
  ADD UNIQUE KEY `uk_order_product` (`id_order`,`id_item`),
  ADD KEY `fk_order_items_item` (`id_item`);

--
-- Индексы таблицы `roles`
--
ALTER TABLE `roles`
  ADD PRIMARY KEY (`id_role`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Индексы таблицы `stores`
--
ALTER TABLE `stores`
  ADD PRIMARY KEY (`id_store`),
  ADD UNIQUE KEY `address` (`address`);

--
-- Индексы таблицы `suppliers`
--
ALTER TABLE `suppliers`
  ADD PRIMARY KEY (`id_supplier`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Индексы таблицы `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id_user`),
  ADD KEY `fk_users` (`id_role`);

--
-- AUTO_INCREMENT для сохранённых таблиц
--

--
-- AUTO_INCREMENT для таблицы `categories`
--
ALTER TABLE `categories`
  MODIFY `id_category` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT для таблицы `items`
--
ALTER TABLE `items`
  MODIFY `id_item` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT для таблицы `manufacturers`
--
ALTER TABLE `manufacturers`
  MODIFY `id_manufacturer` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT для таблицы `orders`
--
ALTER TABLE `orders`
  MODIFY `id_order` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT для таблицы `orders_statuses`
--
ALTER TABLE `orders_statuses`
  MODIFY `id_status` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT для таблицы `order_items`
--
ALTER TABLE `order_items`
  MODIFY `id_order_item` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- AUTO_INCREMENT для таблицы `roles`
--
ALTER TABLE `roles`
  MODIFY `id_role` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT для таблицы `stores`
--
ALTER TABLE `stores`
  MODIFY `id_store` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=37;

--
-- AUTO_INCREMENT для таблицы `suppliers`
--
ALTER TABLE `suppliers`
  MODIFY `id_supplier` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT для таблицы `users`
--
ALTER TABLE `users`
  MODIFY `id_user` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- Ограничения внешнего ключа сохраненных таблиц
--

--
-- Ограничения внешнего ключа таблицы `items`
--
ALTER TABLE `items`
  ADD CONSTRAINT `fk_items_1` FOREIGN KEY (`id_supplier`) REFERENCES `suppliers` (`id_supplier`),
  ADD CONSTRAINT `fk_items_2` FOREIGN KEY (`id_manufacturer`) REFERENCES `manufacturers` (`id_manufacturer`),
  ADD CONSTRAINT `fk_items_3` FOREIGN KEY (`id_category`) REFERENCES `categories` (`id_category`);

--
-- Ограничения внешнего ключа таблицы `orders`
--
ALTER TABLE `orders`
  ADD CONSTRAINT `fk_orders_1` FOREIGN KEY (`id_store`) REFERENCES `stores` (`id_store`),
  ADD CONSTRAINT `fk_orders_2` FOREIGN KEY (`id_user`) REFERENCES `users` (`id_user`),
  ADD CONSTRAINT `fk_orders_3` FOREIGN KEY (`id_status`) REFERENCES `orders_statuses` (`id_status`);

--
-- Ограничения внешнего ключа таблицы `order_items`
--
ALTER TABLE `order_items`
  ADD CONSTRAINT `fk_order_items_item` FOREIGN KEY (`id_item`) REFERENCES `items` (`id_item`),
  ADD CONSTRAINT `fk_order_items_order` FOREIGN KEY (`id_order`) REFERENCES `orders` (`id_order`);

--
-- Ограничения внешнего ключа таблицы `users`
--
ALTER TABLE `users`
  ADD CONSTRAINT `fk_users` FOREIGN KEY (`id_role`) REFERENCES `roles` (`id_role`);
COMMIT;

ALTER TABLE orders DROP INDEX id_user;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
