/*
SQLyog Community v13.1.6 (64 bit)
MySQL - 8.0.31 : Database - locomart_smart_shopping
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`locomart_smart_shopping` /*!40100 DEFAULT CHARACTER SET latin1 */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `locomart_smart_shopping`;

/*Table structure for table `complaints` */

DROP TABLE IF EXISTS `complaints`;

CREATE TABLE `complaints` (
  `complaint_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `complaint` varchar(100) DEFAULT NULL,
  `reply` varchar(100) DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`complaint_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `complaints` */

insert  into `complaints`(`complaint_id`,`user_id`,`complaint`,`reply`,`date_time`) values 
(1,1,'carrot kollulla','sahicho','2023-10-14'),
(2,1,'food is best','okkkkk,.........','2023-10-17'),
(3,2,'cccfieshk','asdfghj','2023-10-18');

/*Table structure for table `delivery` */

DROP TABLE IF EXISTS `delivery`;

CREATE TABLE `delivery` (
  `delivery_id` int NOT NULL AUTO_INCREMENT,
  `order_master_id` int DEFAULT NULL,
  `boy_id` int DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`delivery_id`)
) ENGINE=MyISAM AUTO_INCREMENT=16 DEFAULT CHARSET=latin1;

/*Data for the table `delivery` */

insert  into `delivery`(`delivery_id`,`order_master_id`,`boy_id`,`status`,`date_time`) values 
(1,15,1,'PickUp','2023-10-14'),
(2,14,1,'PickUp','2023-10-14'),
(3,16,1,'PickUp','2023-10-14'),
(4,18,1,'PickUp','2023-10-14'),
(5,20,1,'PickUp','2023-10-14'),
(6,19,1,'PickUp','2023-10-14'),
(7,21,1,'PickUp','2023-10-16'),
(8,22,1,'PickUp','2023-10-16'),
(9,23,1,'PickUp','2023-10-16'),
(10,25,1,'PickUp','2023-10-17'),
(11,24,1,'PickUp','2023-10-17'),
(12,27,1,'PickUp','2023-10-18'),
(13,33,2,'PickUp','2023-10-18'),
(14,35,2,'PickUp','2023-10-18'),
(15,34,2,'PickUp','2023-10-18');

/*Table structure for table `delivery_boys` */

DROP TABLE IF EXISTS `delivery_boys`;

CREATE TABLE `delivery_boys` (
  `boy_id` int NOT NULL AUTO_INCREMENT,
  `login_id` int DEFAULT NULL,
  `first_name` varchar(100) DEFAULT NULL,
  `last_name` varchar(100) DEFAULT NULL,
  `house_name` varchar(100) DEFAULT NULL,
  `place` varchar(100) DEFAULT NULL,
  `pincode` varchar(100) DEFAULT NULL,
  `phone` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `latitude` varchar(100) DEFAULT NULL,
  `longitude` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`boy_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `delivery_boys` */

insert  into `delivery_boys`(`boy_id`,`login_id`,`first_name`,`last_name`,`house_name`,`place`,`pincode`,`phone`,`email`,`latitude`,`longitude`) values 
(1,2,'upamanyu','M','Tattathiparambil','kollam','688524','8921207141','akashaji397@gmail.com','9.621749999999999','76.33116333333334'),
(2,6,'Arun','R','Tattathiparambil','ezhammile','688524','8921207140','akashaji397@gmail.com','',''),
(3,9,'Akash','a','Aji mandhiram manamouzha P O. kadampanad south','chertala','688524','8921207140','akashaji397@gmail.com','','');

/*Table structure for table `login` */

DROP TABLE IF EXISTS `login`;

CREATE TABLE `login` (
  `login_id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(100) DEFAULT NULL,
  `password` varchar(100) DEFAULT NULL,
  `user_type` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`login_id`)
) ENGINE=MyISAM AUTO_INCREMENT=18 DEFAULT CHARSET=latin1;

/*Data for the table `login` */

insert  into `login`(`login_id`,`username`,`password`,`user_type`) values 
(1,'admin','admin','admin'),
(2,'upa','Upa@12345','deliveryboy'),
(4,'s','s','shop'),
(5,'shop','Shop@123','shop'),
(6,'arun','Arun@123','deliveryboy'),
(7,'abhi','abhi','user'),
(8,'Shop','Shop@1234','shop'),
(9,'kash','Kash@123','deliveryboy'),
(10,'lalan','Lalan@123','shop'),
(11,'sreeja','Sreeja@123','shop'),
(12,'kili','Kili@123','shop'),
(13,'anu','Anu@12345','user'),
(14,'laptop','Laptop@123','shop'),
(15,'mobile','Mobil@123','shop'),
(16,'arjun1','Arjun122','shop'),
(17,'akash','akash123','user');

/*Table structure for table `order_details` */

DROP TABLE IF EXISTS `order_details`;

CREATE TABLE `order_details` (
  `order_details_id` int NOT NULL AUTO_INCREMENT,
  `order_master_id` int DEFAULT NULL,
  `product_id` int DEFAULT NULL,
  `quantity` varchar(100) DEFAULT NULL,
  `amount` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`order_details_id`)
) ENGINE=MyISAM AUTO_INCREMENT=55 DEFAULT CHARSET=latin1;

/*Data for the table `order_details` */

insert  into `order_details`(`order_details_id`,`order_master_id`,`product_id`,`quantity`,`amount`) values 
(23,18,3,'1','899'),
(22,18,2,'1','20'),
(21,18,1,'1','4999'),
(19,16,2,'1','20'),
(18,16,1,'1','4999'),
(17,15,1,'1','4999'),
(16,14,2,'1','20'),
(15,14,1,'1','4999'),
(24,19,3,'1','899'),
(26,20,3,'1','899'),
(28,21,2,'1','20'),
(29,21,3,'1','899'),
(30,21,6,'1','899'),
(31,22,1,'1','4999'),
(32,23,6,'1','899'),
(33,24,6,'1','899'),
(34,24,3,'1','899'),
(35,24,1,'1','4999'),
(36,25,1,'1','4999'),
(49,26,10,'1','1201'),
(38,27,9,'1','199'),
(39,28,2,'1','20'),
(50,35,10,'1','1201'),
(41,29,11,'1','499'),
(42,30,11,'1','499'),
(43,31,11,'1','499'),
(44,32,11,'1','499'),
(51,35,6,'1','899'),
(46,33,11,'1','499'),
(47,34,3,'1','899'),
(48,26,6,'2','1798'),
(52,34,2,'1','20'),
(53,34,1,'1','4999'),
(54,36,3,'1','899');

/*Table structure for table `order_master` */

DROP TABLE IF EXISTS `order_master`;

CREATE TABLE `order_master` (
  `order_master_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `shop_id` int DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  `total` varchar(100) DEFAULT NULL,
  `order_status` varchar(100) DEFAULT NULL,
  `qrcode_image` varchar(10000) DEFAULT NULL,
  PRIMARY KEY (`order_master_id`)
) ENGINE=MyISAM AUTO_INCREMENT=37 DEFAULT CHARSET=latin1;

/*Data for the table `order_master` */

insert  into `order_master`(`order_master_id`,`user_id`,`shop_id`,`date_time`,`total`,`order_status`,`qrcode_image`) values 
(18,1,2,'2023-10-14','5918','Delivered','static/qr_code_product/18.png'),
(16,1,2,'2023-10-14','5019','Delivered','static/qr_code_product/16.png'),
(14,1,2,'2023-10-14','5019','Delivered','static/qr_code_product/14.png'),
(15,1,2,'2023-10-14','4999','Delivered','static/qr_code_product/15.png'),
(19,1,2,'2023-10-14','899','Delivered','static/qr_code_product/19.png'),
(20,1,2,'2023-10-14','899','Delivered','static/qr_code_product/20.png'),
(21,1,2,'2023-10-16','1818','Delivered','static/qr_code_product/21.png'),
(22,1,2,'2023-10-16','4999','Delivered','static/qr_code_product/22.png'),
(23,1,2,'2023-10-16','899','Delivered','static/qr_code_product/23.png'),
(24,1,2,'2023-10-16','6797','Delivered','static/qr_code_product/24.png'),
(25,1,2,'2023-10-17','4999','Delivered','static/qr_code_product/25.png'),
(26,1,2,'2023-10-18','2999','Ordered','static/qr_code_product/26.png'),
(27,3,3,'2023-10-18','199','Delivered','static/qr_code_product/27.png'),
(28,2,2,'2023-10-18','20','Ordered','static/qr_code_product/28.png'),
(29,NULL,4,'2023-10-18','499','Pending','image'),
(30,NULL,4,'2023-10-18','499','Pending','image'),
(31,NULL,4,'2023-10-18','499','Pending','image'),
(32,NULL,4,'2023-10-18','499','Pending','image'),
(33,3,4,'2023-10-18','499','Delivered','static/qr_code_product/33.png'),
(34,2,2,'2023-10-18','5918','Delivered','static/qr_code_product/34.png'),
(35,1,3,'2023-10-18','2100','Delivered','static/qr_code_product/35.png'),
(36,1,2,'2023-10-18','899','Ordered','static/qr_code_product/36.png');

/*Table structure for table `payment` */

DROP TABLE IF EXISTS `payment`;

CREATE TABLE `payment` (
  `payment_id` int NOT NULL AUTO_INCREMENT,
  `order_master_id` int DEFAULT NULL,
  `pay_amount` varchar(100) DEFAULT NULL,
  `pay_date` varchar(100) DEFAULT NULL,
  `pay_status` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`payment_id`)
) ENGINE=InnoDB AUTO_INCREMENT=23 DEFAULT CHARSET=latin1;

/*Data for the table `payment` */

insert  into `payment`(`payment_id`,`order_master_id`,`pay_amount`,`pay_date`,`pay_status`) values 
(3,10,'4999','2023-10-14','Paid'),
(4,11,'4999','2023-10-14','Paid'),
(5,14,'5019','2023-10-14','Paid'),
(6,15,'4999','2023-10-14','Paid'),
(7,16,'5019','2023-10-14','Paid'),
(8,18,'5918','2023-10-14','Paid'),
(9,19,'899','2023-10-14','Paid'),
(10,20,'899','2023-10-14','Paid'),
(11,21,'1818','2023-10-16','Paid'),
(12,22,'4999','2023-10-16','Paid'),
(13,23,'899','2023-10-16','Paid'),
(14,24,'6797','2023-10-16','Paid'),
(15,25,'4999','2023-10-17','Paid'),
(16,27,'199','2023-10-18','Paid'),
(17,28,'20','2023-10-18','Paid'),
(18,33,'499','2023-10-18','Paid'),
(19,26,'2999','2023-10-18','Paid'),
(20,35,'2100','2023-10-18','Paid'),
(21,34,'5918','2023-10-18','Paid'),
(22,36,'899','2023-10-18','Paid');

/*Table structure for table `product_category` */

DROP TABLE IF EXISTS `product_category`;

CREATE TABLE `product_category` (
  `category_id` int NOT NULL AUTO_INCREMENT,
  `category_name` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`category_id`)
) ENGINE=MyISAM AUTO_INCREMENT=7 DEFAULT CHARSET=latin1;

/*Data for the table `product_category` */

insert  into `product_category`(`category_id`,`category_name`) values 
(1,'Shoes'),
(2,'Groceries'),
(3,'Fashion'),
(4,'Vegetables'),
(5,'papper'),
(6,'dfghjhgf');

/*Table structure for table `products` */

DROP TABLE IF EXISTS `products`;

CREATE TABLE `products` (
  `product_id` int NOT NULL AUTO_INCREMENT,
  `category_id` int DEFAULT NULL,
  `vendor_id` int DEFAULT NULL,
  `shop_id` int DEFAULT NULL,
  `product_name` varchar(100) DEFAULT NULL,
  `details` varchar(100) DEFAULT NULL,
  `price` varchar(100) DEFAULT NULL,
  `image` varchar(500) DEFAULT NULL,
  PRIMARY KEY (`product_id`)
) ENGINE=MyISAM AUTO_INCREMENT=12 DEFAULT CHARSET=latin1;

/*Data for the table `products` */

insert  into `products`(`product_id`,`category_id`,`vendor_id`,`shop_id`,`product_name`,`details`,`price`,`image`) values 
(1,1,1,2,'walkaro shoes','kashmir wholesale','4999','static/uploads/e3caf019-55f8-4851-b54a-d2b9072e09a3download.jpeg'),
(2,2,0,2,'carrot','its is a vegitable','20','static/uploads/7539e850-4428-4d35-9192-2586af3014a1download (17).jpeg'),
(3,3,0,2,'Body sprey','trusted body friendly product','899','static/uploads/613b71d2-91ff-4a02-a772-cb0e391bbc18whatsapp-image-2022-11-01-at-10-34-04-2-.jpeg'),
(4,4,0,2,'bunch of fruits','fruits and veggies','99','static/uploads/43b73db1-9ec0-4b97-952b-f37fc1323a68download (3).jpeg'),
(5,3,0,3,'face wash','beauty product','100','static/uploads/e2bf3c75-1f12-4d22-a3e1-86bd54289d805e4f2b45-ad21-4605-9ff2-d527b2b5d648f168ae73-ceb9-4d70-b98b-99e5ade144cbimages.jpeg'),
(6,1,2,2,'Shoes(nike)','shoes and sandels','899','static/uploads/8cff9e45-7779-4729-b3a4-5683868cfa70sho.png'),
(7,4,2,2,'Vegetable kit','its is a vegitable','100','static/uploads/4ab0570d-e41c-4fd3-ad81-9ec8becf5831gro.png'),
(8,5,3,2,'papper1','good qulaity papper','10','static/uploads/98d67d09-c630-4bb7-80c9-e3e1dcd198f4b.jpg'),
(9,2,1,3,'Face cerum','beaty product','199','static/uploads/f3de2585-0fb1-480d-bf1a-4205a44eb0dcc1 (2).png'),
(10,3,3,3,'makeup kit','beaty product','1201','static/uploads/5c608414-4543-4df9-aace-f623396fa06abeauty.png'),
(11,5,2,4,'t shirt','wearable products','499','static/uploads/01cd43ed-71b2-4f11-a1ad-051283f771d1t shirt.png');

/*Table structure for table `ratings` */

DROP TABLE IF EXISTS `ratings`;

CREATE TABLE `ratings` (
  `rating_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `product_id` int DEFAULT NULL,
  `rate` varchar(100) DEFAULT NULL,
  `review` varchar(100) DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`rating_id`)
) ENGINE=MyISAM AUTO_INCREMENT=10 DEFAULT CHARSET=latin1;

/*Data for the table `ratings` */

insert  into `ratings`(`rating_id`,`user_id`,`product_id`,`rate`,`review`,`date_time`) values 
(6,1,2,'5.0','good','2023-10-14 16:26:03'),
(5,1,3,'5.0','qetyhhh','2023-10-14 16:18:55'),
(7,1,1,'5.0','gkk','2023-10-14 16:26:09'),
(8,1,6,'5.0','acha hei','2023-10-16 02:20:13'),
(9,2,2,'3.5','kollaamm','2023-10-18 10:36:45');

/*Table structure for table `settodeliver` */

DROP TABLE IF EXISTS `settodeliver`;

CREATE TABLE `settodeliver` (
  `deliver_id` int NOT NULL AUTO_INCREMENT,
  `deliveryboy_id` int DEFAULT NULL,
  `order_master_id` int DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`deliver_id`)
) ENGINE=MyISAM AUTO_INCREMENT=16 DEFAULT CHARSET=latin1;

/*Data for the table `settodeliver` */

insert  into `settodeliver`(`deliver_id`,`deliveryboy_id`,`order_master_id`,`status`) values 
(1,1,15,'Delivered'),
(2,1,14,'Delivered'),
(3,1,16,'Delivered'),
(4,1,18,'Delivered'),
(5,1,20,'Delivered'),
(6,1,19,'Delivered'),
(7,1,21,'Delivered'),
(8,1,22,'Delivered'),
(9,1,23,'Delivered'),
(10,1,25,'Delivered'),
(11,1,24,'Delivered'),
(12,1,27,'Delivered'),
(13,2,33,'Delivered'),
(14,2,35,'Delivered'),
(15,2,34,'Delivered');

/*Table structure for table `shops` */

DROP TABLE IF EXISTS `shops`;

CREATE TABLE `shops` (
  `shop_id` int NOT NULL AUTO_INCREMENT,
  `login_id` int DEFAULT NULL,
  `shop_name` varchar(100) DEFAULT NULL,
  `place` varchar(100) DEFAULT NULL,
  `landmark` varchar(100) DEFAULT NULL,
  `phone` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  `shop_image` varchar(1000) DEFAULT NULL,
  `latitude` varchar(100) DEFAULT NULL,
  `longitude` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`shop_id`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;

/*Data for the table `shops` */

insert  into `shops`(`shop_id`,`login_id`,`shop_name`,`place`,`landmark`,`phone`,`email`,`status`,`shop_image`,`latitude`,`longitude`) values 
(3,10,'lalans shop','chertala','sn college','9876543219','akashaji397@gmail.com','accept','static/uploads/c83da40d-c743-4b43-8d4a-60d24e7d6e5dshop.2.jpeg','9.98089659742502','76.27665996551514'),
(2,8,'shop','shop','shop','1234567876','akashaji397@gmail.com','accept','static/uploads/3e90fdcd-85c8-4225-87d1-01d1b84d3077shop.1.jpeg','9.97928042082567','76.27909083065124'),
(4,11,'shes boutique','ezhammile','st thomas','1234567876','akashaji397@gmail.com','accept','static/uploads/27bf7136-8294-4fab-a4e6-b0dd607aacc9images (1).jpeg','9.981703666107377','76.29891771968933'),
(5,12,'Cake shop','kollam','sn college','9876543234','akashaji397@gmail.com','accept','static/uploads/450aea8e-b1f2-489a-a699-0fbfd14a1f46c1 (1).webp','9.990156705877874','76.28029246028991'),
(6,14,'Laptop shop','kollam','sn college','8921207141','akashaji397@gmail.com','accept','static/uploads/5c20b73c-ecd0-41b5-8041-0fa0c165df58cat1.png','9.970122648377892','76.29479784664245'),
(7,15,'mobile','chertala','st thomas','9876543234','akashaji397@gmail.com','accept','static/uploads/a87b5684-5807-48e6-a447-bfaa18caaf22product1 (2).png','9.97679711390809','76.29077727235311'),
(8,16,'chaalu blackwaters','neendakara','ezupunna','8089106882','adffgg@gmail.com','accept','static/uploads/d61c2af7-b37d-414f-bddf-109e7acd61eagro.png','','');

/*Table structure for table `stocks` */

DROP TABLE IF EXISTS `stocks`;

CREATE TABLE `stocks` (
  `stock_id` int NOT NULL AUTO_INCREMENT,
  `product_id` int DEFAULT NULL,
  `quantity` varchar(100) DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`stock_id`)
) ENGINE=MyISAM AUTO_INCREMENT=12 DEFAULT CHARSET=latin1;

/*Data for the table `stocks` */

insert  into `stocks`(`stock_id`,`product_id`,`quantity`,`date_time`) values 
(1,1,'15','2023-10-14 10:55:32'),
(2,2,'10','2023-10-15 13:37:55'),
(3,3,'5','2023-10-14 10:56:57'),
(4,4,'0','2023-10-14'),
(5,6,'8','2023-10-16'),
(6,7,'10','2023-10-16'),
(7,8,'20','2023-10-17 12:33:32'),
(8,9,'9','2023-10-18'),
(9,5,'10','2023-10-18'),
(10,10,'8','2023-10-18'),
(11,11,'9','2023-10-18');

/*Table structure for table `suggestions` */

DROP TABLE IF EXISTS `suggestions`;

CREATE TABLE `suggestions` (
  `suggestion_id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `product_id` int DEFAULT NULL,
  PRIMARY KEY (`suggestion_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

/*Data for the table `suggestions` */

/*Table structure for table `users` */

DROP TABLE IF EXISTS `users`;

CREATE TABLE `users` (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `login_id` int DEFAULT NULL,
  `first_name` varchar(100) DEFAULT NULL,
  `last_name` varchar(100) DEFAULT NULL,
  `house_name` varchar(100) DEFAULT NULL,
  `place` varchar(100) DEFAULT NULL,
  `pincode` varchar(100) DEFAULT NULL,
  `phone` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `latitude` varchar(100) DEFAULT NULL,
  `longitude` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`user_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `users` */

insert  into `users`(`user_id`,`login_id`,`first_name`,`last_name`,`house_name`,`place`,`pincode`,`phone`,`email`,`latitude`,`longitude`) values 
(1,7,'Abhishek','mr','arunodhayam','kollam','691553','8943191252','abhimrkuttan641@gmail.com','9.97629892','76.28618489'),
(2,13,'ywuwh36','ywu','nsjsidndjkd','hssjisnsns','44284','8921207140','akash@gmail.com','9.97635094','76.28621108'),
(3,17,'abhi','akash','arunodayam','kajabab','691512','6789102341','monoobsvo@gmail.com','9.6159707','76.3306225');

/*Table structure for table `vendors` */

DROP TABLE IF EXISTS `vendors`;

CREATE TABLE `vendors` (
  `vendor_id` int NOT NULL AUTO_INCREMENT,
  `company_name` varchar(100) DEFAULT NULL,
  `details` varchar(100) DEFAULT NULL,
  `est_year` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`vendor_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `vendors` */

insert  into `vendors`(`vendor_id`,`company_name`,`details`,`est_year`) values 
(1,'Aswin vendor','kashmir wholesale','2000-10-10'),
(2,'Suresh vendor','Jammu wholesale','1993-11-11'),
(3,'arjun','thoravoor','4666-03-12');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
