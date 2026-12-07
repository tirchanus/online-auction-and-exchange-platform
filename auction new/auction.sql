-- phpMyAdmin SQL Dump
-- version 3.3.9
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Apr 26, 2023 at 03:29 PM
-- Server version: 5.5.8
-- PHP Version: 5.3.5

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `auction`
--

-- --------------------------------------------------------

--
-- Table structure for table `addauction`
--

CREATE TABLE IF NOT EXISTS `addauction` (
  `bid` int(10) NOT NULL AUTO_INCREMENT,
  `itemname` varchar(60) NOT NULL,
  `category` varchar(50) NOT NULL,
  `img` varchar(50) NOT NULL,
  `description` varchar(50) NOT NULL,
  `startamount` varchar(20) NOT NULL,
  `date` date NOT NULL,
  `rqid` varchar(10) NOT NULL,
  `status` varchar(50) NOT NULL,
  `state` varchar(10) NOT NULL,
  PRIMARY KEY (`bid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=4 ;

--
-- Dumping data for table `addauction`
--

INSERT INTO `addauction` (`bid`, `itemname`, `category`, `img`, `description`, `startamount`, `date`, `rqid`, `status`, `state`) VALUES
(1, 'Kia Seltos', 'Four Wheeler', 'uploads/Kia_Seltos.jpeg', 'Kia white seltos, good condition, 10000kms run', '100000', '2022-11-13', '1', 'for sale', '1'),
(2, 'Honda Jazz', 'Four Wheeler', 'uploads/jazz.webp', 'red color jazz 2019 model', '800000', '2023-04-27', '1', 'for sale', '1'),
(3, 'RE Interceptor 650', 'Two Wheeler', 'uploads/int.png', 'Royal Enfield Interceptor Baker Express 650', '350000', '2023-05-04', '1', 'for sale', '1');

-- --------------------------------------------------------

--
-- Table structure for table `addcategory`
--

CREATE TABLE IF NOT EXISTS `addcategory` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `category` varchar(60) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `addcategory`
--


-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE IF NOT EXISTS `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(80) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `auth_group`
--


-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE IF NOT EXISTS `auth_group_permissions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `group_id` (`group_id`,`permission_id`),
  KEY `auth_group_permissi_permission_id_23962d04_fk_auth_permission_id` (`permission_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `auth_group_permissions`
--


-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE IF NOT EXISTS `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `content_type_id` (`content_type_id`,`codename`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=22 ;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can add permission', 2, 'add_permission'),
(5, 'Can change permission', 2, 'change_permission'),
(6, 'Can delete permission', 2, 'delete_permission'),
(7, 'Can add group', 3, 'add_group'),
(8, 'Can change group', 3, 'change_group'),
(9, 'Can delete group', 3, 'delete_group'),
(10, 'Can add user', 4, 'add_user'),
(11, 'Can change user', 4, 'change_user'),
(12, 'Can delete user', 4, 'delete_user'),
(13, 'Can add content type', 5, 'add_contenttype'),
(14, 'Can change content type', 5, 'change_contenttype'),
(15, 'Can delete content type', 5, 'delete_contenttype'),
(16, 'Can add session', 6, 'add_session'),
(17, 'Can change session', 6, 'change_session'),
(18, 'Can delete session', 6, 'delete_session'),
(19, 'Can add auction item', 7, 'add_auctionitem'),
(20, 'Can change auction item', 7, 'change_auctionitem'),
(21, 'Can delete auction item', 7, 'delete_auctionitem');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

CREATE TABLE IF NOT EXISTS `auth_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(30) NOT NULL,
  `first_name` varchar(30) NOT NULL,
  `last_name` varchar(30) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `auth_user`
--


-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

CREATE TABLE IF NOT EXISTS `auth_user_groups` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_30a071c9_fk_auth_group_id` (`group_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `auth_user_groups`
--


-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

CREATE TABLE IF NOT EXISTS `auth_user_user_permissions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `user_id` (`user_id`,`permission_id`),
  KEY `auth_user_user_perm_permission_id_3d7071f0_fk_auth_permission_id` (`permission_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `auth_user_user_permissions`
--


-- --------------------------------------------------------

--
-- Table structure for table `bank`
--

CREATE TABLE IF NOT EXISTS `bank` (
  `rid` int(10) NOT NULL AUTO_INCREMENT,
  `name` varchar(40) NOT NULL,
  `address` varchar(70) NOT NULL,
  `city` varchar(40) NOT NULL,
  `district` varchar(30) NOT NULL,
  `pincode` varchar(10) NOT NULL,
  `phno` varchar(15) NOT NULL,
  `email` varchar(50) NOT NULL,
  `regno` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`rid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `bank`
--

INSERT INTO `bank` (`rid`, `name`, `address`, `city`, `district`, `pincode`, `phno`, `email`, `regno`) VALUES
(1, 'bajaj', 'kochi', 'ernakulam', 'ernakulam', '682016', '9887655412', 'bajaj@gmail.com', 'kp025896');

-- --------------------------------------------------------

--
-- Table structure for table `bidding`
--

CREATE TABLE IF NOT EXISTS `bidding` (
  `no` int(10) NOT NULL AUTO_INCREMENT,
  `bidid` int(10) NOT NULL,
  `bidpid` int(10) NOT NULL,
  `bidamount` int(10) NOT NULL,
  `email` varchar(30) NOT NULL,
  `uid` int(10) NOT NULL,
  PRIMARY KEY (`no`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=8 ;

--
-- Dumping data for table `bidding`
--

INSERT INTO `bidding` (`no`, `bidid`, `bidpid`, `bidamount`, `email`, `uid`) VALUES
(1, 1, 0, 120000, 'ss@gmail.com', 2),
(2, 1, 0, 150000, 'qq@gmail.com', 3),
(3, 2, 0, 800002, 'ss@gmail.com', 2),
(4, 2, 0, 800005, 'ss@gmail.com', 2),
(5, 3, 0, 350000, 'qq@gmail.com', 3),
(6, 3, 0, 350001, 'qq@gmail.com', 3),
(7, 3, 0, 350005, 'ss@gmail.com', 2);

-- --------------------------------------------------------

--
-- Table structure for table `biditem`
--

CREATE TABLE IF NOT EXISTS `biditem` (
  `bidrq` int(10) NOT NULL AUTO_INCREMENT,
  `bidno` int(10) NOT NULL,
  `bidto` int(10) NOT NULL,
  `amount` int(10) NOT NULL,
  PRIMARY KEY (`bidrq`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=4 ;

--
-- Dumping data for table `biditem`
--

INSERT INTO `biditem` (`bidrq`, `bidno`, `bidto`, `amount`) VALUES
(1, 1, 3, 150000),
(2, 2, 2, 800005),
(3, 3, 2, 350005);

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE IF NOT EXISTS `django_admin_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `action_time` datetime NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) unsigned NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin__content_type_id_5151027a_fk_django_content_type_id` (`content_type_id`),
  KEY `django_admin_log_user_id_1c5f563_fk_auth_user_id` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `django_admin_log`
--


-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE IF NOT EXISTS `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_3ec8c61c_uniq` (`app_label`,`model`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=8 ;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(7, 'auctionapp', 'auctionitem'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=11 ;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2021-11-19 07:52:13'),
(2, 'auth', '0001_initial', '2021-11-19 07:52:19'),
(3, 'admin', '0001_initial', '2021-11-19 07:52:20'),
(4, 'contenttypes', '0002_remove_content_type_name', '2021-11-19 07:52:20'),
(5, 'auth', '0002_alter_permission_name_max_length', '2021-11-19 07:52:20'),
(6, 'auth', '0003_alter_user_email_max_length', '2021-11-19 07:52:20'),
(7, 'auth', '0004_alter_user_username_opts', '2021-11-19 07:52:20'),
(8, 'auth', '0005_alter_user_last_login_null', '2021-11-19 07:52:21'),
(9, 'auth', '0006_require_contenttypes_0002', '2021-11-19 07:52:21'),
(10, 'sessions', '0001_initial', '2021-11-19 07:52:22');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE IF NOT EXISTS `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_de54fa62` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('00gfhk6l1tk4iotevj94nfbb6f2z207s', 'MmYxOWQ4MDc4M2FhODdmNWI3OGQxYjM3MWY0MjM1ZjE4NGFmNjVlNjp7InVzZXJuYW1lIjoiYmFqYWpAZ21haWwuY29tIiwidXR5cGUiOiJiYW5rIiwidXBhc3MiOiJiYWphakAxMjMiLCJ1aWQiOjF9', '2022-11-06 09:41:55'),
('137t82k6izxruyzx74ra5ogr73s0ijda', 'MjhkODZkMjliZjE2M2RkMzg4ZTU4YmQ4NjMwNTRlOWNiZDJiM2Y5Yzp7InVzZXJuYW1lIjoiYWRtaW4iLCJ1dHlwZSI6ImFkbWluIiwidXBhc3MiOiJhZG1pbiIsInVpZCI6MH0=', '2022-10-23 18:26:45'),
('1scd2uchqdybxgqwet9ylmkd891rjrev', 'YjMxNTRhODFlNDIzZjg2NmU2NmRlM2U2N2RlZGNiODRmMzg3NWViYTp7InVzZXJuYW1lIjoiYWRtaW4iLCJ1cGFzcyI6ImFkbWluIn0=', '2022-11-29 07:20:57'),
('1wpinpaqr9rakfnq1rtgg81wenzoc1dg', 'Njc0NzMzNTgwODU5OTQ2YzBmMDgwZWQyNWRkYmEyOGYzMjU0NzdmZTp7InVzZXJuYW1lIjoicXFAZ21haWwuY29tIiwidXBhc3MiOiJxcXFxcXEifQ==', '2022-11-07 22:06:42'),
('4okkz3tkzavumenjq9ypff3p498oq0ed', 'YzljMTdhMzcwODcxOTBkMTE0MzE3ZGUwMTk4YjIwZGUzNzdlYmVkNzp7InVzZXJuYW1lIjoic3NAZ21haWwuY29tIiwidXBhc3MiOiJzc3Nzc3MifQ==', '2023-05-10 15:29:38'),
('547rqfx74k7rbqbhgzlqlolvruqxj8ok', 'NDg0ZWVjNDg1MGMxNGVkZDNjOGM5ZDU0YTQ5MWY0Yzg2MzU2ODBhNzp7InVzZXJuYW1lIjoic3NAZ21haWwuY29tIiwidXR5cGUiOiJ1c2VyIiwidXBhc3MiOiJzc3Nzc3MiLCJ1aWQiOjJ9', '2022-11-06 19:33:40'),
('cj2x27j3vzpmj3yzgqpyhv1tn4k8xt82', 'MjhkODZkMjliZjE2M2RkMzg4ZTU4YmQ4NjMwNTRlOWNiZDJiM2Y5Yzp7InVzZXJuYW1lIjoiYWRtaW4iLCJ1dHlwZSI6ImFkbWluIiwidXBhc3MiOiJhZG1pbiIsInVpZCI6MH0=', '2021-12-03 09:26:59'),
('f0hup0iqdn2qnuf9h8tu6yoehbqqun6z', 'NDNlNzIwNDE1MTllMzllZWI1NTNlZGVkYTQ5YWM4ZmMwNmIxNTk5ODp7InVzZXJuYW1lIjoicXFAZ21haWwuY29tIiwidXR5cGUiOiJ1c2VyIiwidXBhc3MiOiJxcXFxcXEiLCJ1aWQiOjN9', '2023-05-01 08:37:46'),
('jqvbdrstp0scsjvlzacqtcxkzr94n3ow', 'NDg0ZWVjNDg1MGMxNGVkZDNjOGM5ZDU0YTQ5MWY0Yzg2MzU2ODBhNzp7InVzZXJuYW1lIjoic3NAZ21haWwuY29tIiwidXR5cGUiOiJ1c2VyIiwidXBhc3MiOiJzc3Nzc3MiLCJ1aWQiOjJ9', '2022-11-30 15:08:49'),
('n7tnryxvnlh0kv454ar3w17qq9i56u0h', 'YjMxNTRhODFlNDIzZjg2NmU2NmRlM2U2N2RlZGNiODRmMzg3NWViYTp7InVzZXJuYW1lIjoiYWRtaW4iLCJ1cGFzcyI6ImFkbWluIn0=', '2022-10-22 13:23:12'),
('vw9tbdzcgyqjntha8q6k2i7zplyuiiue', 'Mzg4ZDA5NjE4OWM5MzZlYmI3ZDdhMjY5YzM4ZjkzOWE4YjVjMTk0Njp7InVzZXJuYW1lIjoic25laGFAZ21haWwuY29tIiwidXR5cGUiOiJ1c2VyIiwidXBhc3MiOiJhc2Rhc2QiLCJ1aWQiOjJ9', '2021-12-06 09:55:37'),
('w5t0q02xdsfuvw83da4ewtntsk68fcjq', 'MmYxOWQ4MDc4M2FhODdmNWI3OGQxYjM3MWY0MjM1ZjE4NGFmNjVlNjp7InVzZXJuYW1lIjoiYmFqYWpAZ21haWwuY29tIiwidXR5cGUiOiJiYW5rIiwidXBhc3MiOiJiYWphakAxMjMiLCJ1aWQiOjF9', '2022-11-28 15:01:46');

-- --------------------------------------------------------

--
-- Table structure for table `exchproduct`
--

CREATE TABLE IF NOT EXISTS `exchproduct` (
  `epid` int(11) NOT NULL AUTO_INCREMENT,
  `epname` varchar(50) DEFAULT NULL,
  `ecategory` varchar(50) DEFAULT NULL,
  `epdesc` varchar(50) DEFAULT NULL,
  `epimg` varchar(50) DEFAULT NULL,
  `eprate` varchar(11) DEFAULT NULL,
  `uid` varchar(11) DEFAULT NULL,
  `estatus` varchar(20) DEFAULT NULL,
  `bid` varchar(11) DEFAULT NULL,
  PRIMARY KEY (`epid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `exchproduct`
--

INSERT INTO `exchproduct` (`epid`, `epname`, `ecategory`, `epdesc`, `epimg`, `eprate`, `uid`, `estatus`, `bid`) VALUES
(1, 'hg', 'Antique', 'asdsd', 'uploads/download_yhTeXtC.jpg', '12000', '2', 'approved', '1');

-- --------------------------------------------------------

--
-- Table structure for table `feedback`
--

CREATE TABLE IF NOT EXISTS `feedback` (
  `fid` int(10) NOT NULL AUTO_INCREMENT,
  `description` varchar(70) NOT NULL,
  PRIMARY KEY (`fid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=3 ;

--
-- Dumping data for table `feedback`
--

INSERT INTO `feedback` (`fid`, `description`) VALUES
(1, ' good '),
(2, 'usefull');

-- --------------------------------------------------------

--
-- Table structure for table `login`
--

CREATE TABLE IF NOT EXISTS `login` (
  `uid` int(10) NOT NULL,
  `username` varchar(40) NOT NULL,
  `password` varchar(10) NOT NULL,
  `usertype` varchar(20) NOT NULL,
  `state` varchar(40) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `login`
--

INSERT INTO `login` (`uid`, `username`, `password`, `usertype`, `state`) VALUES
(0, 'admin', 'admin', 'admin', 'true'),
(1, 'bajaj@gmail.com', 'bajaj@123', 'bank', 'true'),
(2, 'ss@gmail.com', 'ssssss', 'user', 'true'),
(3, 'qq@gmail.com', 'qqqqqq', 'user', 'true');

-- --------------------------------------------------------

--
-- Table structure for table `msg`
--

CREATE TABLE IF NOT EXISTS `msg` (
  `mid` int(10) NOT NULL AUTO_INCREMENT,
  `email` varchar(40) NOT NULL,
  `amount` int(10) NOT NULL,
  `uid` int(10) NOT NULL,
  `msg` varchar(50) NOT NULL,
  PRIMARY KEY (`mid`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1 AUTO_INCREMENT=1 ;

--
-- Dumping data for table `msg`
--


-- --------------------------------------------------------

--
-- Table structure for table `payment`
--

CREATE TABLE IF NOT EXISTS `payment` (
  `pid` int(10) NOT NULL AUTO_INCREMENT,
  `amt` int(10) NOT NULL,
  `bid` int(11) DEFAULT NULL,
  `uid` int(11) DEFAULT NULL,
  PRIMARY KEY (`pid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `payment`
--


-- --------------------------------------------------------

--
-- Table structure for table `user`
--

CREATE TABLE IF NOT EXISTS `user` (
  `rid` int(10) NOT NULL AUTO_INCREMENT,
  `name` varchar(40) NOT NULL,
  `address` varchar(70) NOT NULL,
  `city` varchar(40) NOT NULL,
  `district` varchar(30) NOT NULL,
  `pincode` varchar(10) NOT NULL,
  `phno` varchar(15) NOT NULL,
  `email` varchar(50) NOT NULL,
  PRIMARY KEY (`rid`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=4 ;

--
-- Dumping data for table `user`
--

INSERT INTO `user` (`rid`, `name`, `address`, `city`, `district`, `pincode`, `phno`, `email`) VALUES
(2, 'ss', 'kochi', 'kochi', 'ernakulam', '682016', '7845126534', 'ss@gmail.com'),
(3, 'qq', 'kochi', 'ernakulam', 'ernakulam', '682016', '7845326598', 'qq@gmail.com');

--
-- Constraints for dumped tables
--

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissions_group_id_58c48ba9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_group_permissi_permission_id_23962d04_fk_auth_permission_id` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permissi_content_type_id_51277a81_fk_django_content_type_id` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_30a071c9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_24702650_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permissions_user_id_7cd7acb6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  ADD CONSTRAINT `auth_user_user_perm_permission_id_3d7071f0_fk_auth_permission_id` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_user_id_1c5f563_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  ADD CONSTRAINT `django_admin__content_type_id_5151027a_fk_django_content_type_id` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);
