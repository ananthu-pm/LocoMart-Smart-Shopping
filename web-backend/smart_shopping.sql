/*
SQLyog Ultimate v11.11 (64 bit)
MySQL - 5.7.9 : Database - smart_shopping
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`smart_shopping` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `smart_shopping`;

/*Table structure for table `complaints` */

DROP TABLE IF EXISTS `complaints`;

CREATE TABLE `complaints` (
  `complaint_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `complaint` varchar(100) DEFAULT NULL,
  `reply` varchar(100) DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`complaint_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `complaints` */

insert  into `complaints`(`complaint_id`,`user_id`,`complaint`,`reply`,`date_time`) values (1,1,'sdfghbjjn','xzcvb','2/3/21'),(2,2,'sfg','pending','2021-05-04'),(3,2,'f','pending','2021-05-09');

/*Table structure for table `delivery` */

DROP TABLE IF EXISTS `delivery`;

CREATE TABLE `delivery` (
  `delivery_id` int(11) NOT NULL AUTO_INCREMENT,
  `order_master_id` int(11) DEFAULT NULL,
  `boy_id` int(11) DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`delivery_id`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `delivery` */

insert  into `delivery`(`delivery_id`,`order_master_id`,`boy_id`,`status`,`date_time`) values (1,1,1,'delivered','2021-03-15 10:19:35');

/*Table structure for table `delivery_boys` */

DROP TABLE IF EXISTS `delivery_boys`;

CREATE TABLE `delivery_boys` (
  `boy_id` int(11) NOT NULL AUTO_INCREMENT,
  `login_id` int(11) DEFAULT NULL,
  `first_name` varchar(100) DEFAULT NULL,
  `last_name` varchar(100) DEFAULT NULL,
  `house_name` varchar(100) DEFAULT NULL,
  `place` varchar(100) DEFAULT NULL,
  `pincode` varchar(100) DEFAULT NULL,
  `phone` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`boy_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `delivery_boys` */

insert  into `delivery_boys`(`boy_id`,`login_id`,`first_name`,`last_name`,`house_name`,`place`,`pincode`,`phone`,`email`) values (1,8,'sdfg','dfgh','dfgt','frty','234567','1234567890','ss@g.com');

/*Table structure for table `login` */

DROP TABLE IF EXISTS `login`;

CREATE TABLE `login` (
  `login_id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(100) DEFAULT NULL,
  `password` varchar(100) DEFAULT NULL,
  `user_type` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`login_id`)
) ENGINE=MyISAM AUTO_INCREMENT=12 DEFAULT CHARSET=latin1;

/*Data for the table `login` */

insert  into `login`(`login_id`,`username`,`password`,`user_type`) values (1,'admin','admin','admin'),(2,'ymc','ymc','shop'),(3,'imt','imt','shop'),(4,'kkm','kkm','shop'),(5,'smd','smd','shop'),(6,'bts','bts','user'),(7,'imark','imark','shop'),(8,'ss','ss','deliveryboy'),(9,'ww','ww','deliveryboy'),(10,'kmt','kmt','pending'),(11,'sachin','sachin','user');

/*Table structure for table `order_details` */

DROP TABLE IF EXISTS `order_details`;

CREATE TABLE `order_details` (
  `order_details_id` int(11) NOT NULL AUTO_INCREMENT,
  `order_master_id` int(11) DEFAULT NULL,
  `product_id` int(11) DEFAULT NULL,
  `quantity` varchar(100) DEFAULT NULL,
  `amount` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`order_details_id`)
) ENGINE=MyISAM AUTO_INCREMENT=10 DEFAULT CHARSET=latin1;

/*Data for the table `order_details` */

insert  into `order_details`(`order_details_id`,`order_master_id`,`product_id`,`quantity`,`amount`) values (1,1,1,'3','678'),(2,2,1,'10','5600'),(7,2,7,'5','1750'),(8,3,1,'2','1120'),(9,3,8,'1','45');

/*Table structure for table `order_master` */

DROP TABLE IF EXISTS `order_master`;

CREATE TABLE `order_master` (
  `order_master_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `shop_id` int(11) DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  `total` varchar(100) DEFAULT NULL,
  `order_status` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`order_master_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `order_master` */

insert  into `order_master`(`order_master_id`,`user_id`,`shop_id`,`date_time`,`total`,`order_status`) values (1,1,1,'2/3/24','450','delivered'),(2,2,1,'2021-05-08 11:24:20','7350','Delivered'),(3,2,1,'2021-05-11 07:42:00','1165','Delivered');

/*Table structure for table `product_category` */

DROP TABLE IF EXISTS `product_category`;

CREATE TABLE `product_category` (
  `category_id` int(11) NOT NULL AUTO_INCREMENT,
  `category_name` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`category_id`)
) ENGINE=MyISAM AUTO_INCREMENT=10 DEFAULT CHARSET=latin1;

/*Data for the table `product_category` */

insert  into `product_category`(`category_id`,`category_name`) values (1,'s1'),(2,'s2'),(3,'s3'),(6,'s4');

/*Table structure for table `products` */

DROP TABLE IF EXISTS `products`;

CREATE TABLE `products` (
  `product_id` int(11) NOT NULL AUTO_INCREMENT,
  `category_id` int(11) DEFAULT NULL,
  `vendor_id` int(11) DEFAULT NULL,
  `shop_id` int(11) DEFAULT NULL,
  `product_name` varchar(100) DEFAULT NULL,
  `details` varchar(100) DEFAULT NULL,
  `price` varchar(100) DEFAULT NULL,
  `image` varchar(500) DEFAULT NULL,
  PRIMARY KEY (`product_id`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;

/*Data for the table `products` */

insert  into `products`(`product_id`,`category_id`,`vendor_id`,`shop_id`,`product_name`,`details`,`price`,`image`) values (1,1,1,1,'wps','dgfdc jhggfv iuuthb','560','static/uploads/36f17fa9-d76e-4ace-8910-ccd050c69961wallpaper.jpg'),(2,1,1,1,'wps','dgfdc jhggfv iuuthb','560','static/uploads/4655ca6b-1d05-4716-8050-ef3c3a7c3853wallpaper.jpg'),(3,2,2,1,'svs','dbgzf','160','static/uploads/625af92a-a5fc-4046-b338-aed21293df38453456.jpg'),(4,1,1,1,'sssss','sbg','234','static/uploads/cc6d8380-e684-4863-9ba8-c5c92ae12ad3453289.jpg'),(7,1,4,1,'smps','testingsss','350','static/uploads/f1c151e6-e059-4881-a710-70485422bf16paris.jpg'),(8,1,1,1,'adsfg','dsfg','45','static/uploads/d827df67-eed5-4405-a989-ed022b3cf010453456.jpg');

/*Table structure for table `ratings` */

DROP TABLE IF EXISTS `ratings`;

CREATE TABLE `ratings` (
  `rating_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `product_id` int(11) DEFAULT NULL,
  `rate` varchar(100) DEFAULT NULL,
  `review` varchar(100) DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`rating_id`)
) ENGINE=MyISAM AUTO_INCREMENT=7 DEFAULT CHARSET=latin1;

/*Data for the table `ratings` */

insert  into `ratings`(`rating_id`,`user_id`,`product_id`,`rate`,`review`,`date_time`) values (1,1,1,'4','good','2/3/21'),(2,1,2,'4','good','2/4/21'),(3,1,3,'3','average','2/2/21'),(4,1,4,'5','good','2/2/21'),(5,2,1,'1.5','good','2021-05-09 18:08:13'),(6,2,7,'5.0','nice','2021-05-09 18:08:29');

/*Table structure for table `settodeliver` */

DROP TABLE IF EXISTS `settodeliver`;

CREATE TABLE `settodeliver` (
  `deliver_id` int(11) NOT NULL AUTO_INCREMENT,
  `deliveryboy_id` int(11) DEFAULT NULL,
  `order_master_id` int(11) DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`deliver_id`)
) ENGINE=MyISAM AUTO_INCREMENT=5 DEFAULT CHARSET=latin1;

/*Data for the table `settodeliver` */

insert  into `settodeliver`(`deliver_id`,`deliveryboy_id`,`order_master_id`,`status`) values (4,1,2,'Delivered');

/*Table structure for table `shops` */

DROP TABLE IF EXISTS `shops`;

CREATE TABLE `shops` (
  `shop_id` int(11) NOT NULL AUTO_INCREMENT,
  `login_id` int(11) DEFAULT NULL,
  `shop_name` varchar(100) DEFAULT NULL,
  `place` varchar(100) DEFAULT NULL,
  `landmark` varchar(100) DEFAULT NULL,
  `phone` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`shop_id`)
) ENGINE=MyISAM AUTO_INCREMENT=8 DEFAULT CHARSET=latin1;

/*Data for the table `shops` */

insert  into `shops`(`shop_id`,`login_id`,`shop_name`,`place`,`landmark`,`phone`,`email`,`status`) values (1,2,'ymc','svzb','dgbz','4567890123','ymc@g.com','accept'),(2,3,'imt','fxb','zb','3456789012','imt@gmail.com','accept'),(3,4,'kkm','dsbg','gbb','6655434323','kkm@g.com','accept'),(4,5,'smd','dsbg','dzb','2345678901','smd@g.com','accept'),(5,6,'bts','ddn','fnhkm','1234567890','bts@g.com','accept'),(6,7,'i mark','sxcvbn','dfghj','8765432340','imark@g.com','accept'),(7,10,'kmt','fghj','rtyj','5467897656','kmt@g.com','pending');

/*Table structure for table `stocks` */

DROP TABLE IF EXISTS `stocks`;

CREATE TABLE `stocks` (
  `stock_id` int(11) NOT NULL AUTO_INCREMENT,
  `product_id` int(11) DEFAULT NULL,
  `quantity` varchar(100) DEFAULT NULL,
  `date_time` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`stock_id`)
) ENGINE=MyISAM AUTO_INCREMENT=14 DEFAULT CHARSET=latin1;

/*Data for the table `stocks` */

insert  into `stocks`(`stock_id`,`product_id`,`quantity`,`date_time`) values (1,1,'-6','2021-03-16 09:12:40'),(2,3,'34','2021-03-16 09:13:16'),(6,2,'51','2021-03-16 09:14:50'),(5,7,'8','2021-03-01'),(9,7,'10','2021-03-01');

/*Table structure for table `suggestions` */

DROP TABLE IF EXISTS `suggestions`;

CREATE TABLE `suggestions` (
  `suggestion_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `product_id` int(11) DEFAULT NULL,
  PRIMARY KEY (`suggestion_id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `suggestions` */

insert  into `suggestions`(`suggestion_id`,`user_id`,`product_id`) values (1,2,8),(2,2,1);

/*Table structure for table `users` */

DROP TABLE IF EXISTS `users`;

CREATE TABLE `users` (
  `user_id` int(11) NOT NULL AUTO_INCREMENT,
  `login_id` int(11) DEFAULT NULL,
  `first_name` varchar(100) DEFAULT NULL,
  `last_name` varchar(100) DEFAULT NULL,
  `house_name` varchar(100) DEFAULT NULL,
  `place` varchar(100) DEFAULT NULL,
  `pincode` varchar(100) DEFAULT NULL,
  `phone` varchar(100) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`user_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `users` */

insert  into `users`(`user_id`,`login_id`,`first_name`,`last_name`,`house_name`,`place`,`pincode`,`phone`,`email`) values (1,6,'anu','s','fghbn','dfghj','490679','5678675645','anu@g.com'),(2,11,'sachin','k','mrf','india','369852','9078654321','sachin@gmail.com');

/*Table structure for table `vendors` */

DROP TABLE IF EXISTS `vendors`;

CREATE TABLE `vendors` (
  `vendor_id` int(11) NOT NULL AUTO_INCREMENT,
  `company_name` varchar(100) DEFAULT NULL,
  `details` varchar(100) DEFAULT NULL,
  `est_year` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`vendor_id`)
) ENGINE=MyISAM AUTO_INCREMENT=11 DEFAULT CHARSET=latin1;

/*Data for the table `vendors` */

insert  into `vendors`(`vendor_id`,`company_name`,`details`,`est_year`) values (1,'herald','dfzdzv hggdh jgfgffjvjg','2021-11-01'),(2,'retro','fsdxcv fjj hjgfjrhf','2010-08-01'),(4,'hm','fdsfx hggdh jgfgffjvjg','2001-03-28');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
